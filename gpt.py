import torch
import torch.nn as nn
from torch.nn import functional as F
import time
import os
from datetime import datetime
import tiktoken

start_time_script = time.time()

# Laden oder Trainieren des Modells
load_pretrained_model = False  # Setzen Sie dies auf True, um vorab trainierte Gewichte zu laden
continue_training = False # Setzen Sie dies auf True, um das Training fortzusetzen
model_weights_path = 'model_weights_big_20231229_102911.pth'  # Pfad zur Datei mit den Modellgewichten
evaluate_model = False  # Setzen Sie dies auf True, um das Modell zu evaluieren
generate_n = 1000#500 #Anzahl der zu generierenden Zeichen

run = 'big' # 'big' or 'small

if run == 'big':
    # hyperparameters
    batch_size = 2#6#12#24#64#32 # how many independent sequences will we process in parallel?
    block_size = 256#256#8 # what is the maximum context length for predictions?
    max_iters = 10000 # 5001
    eval_interval = 10000 #500
    learning_rate = 3e-4 # Decrease learning rate because the self attention cannot tolerate higher rates 1e-2
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    #device = 'cpu' # XXX_DEBUG
    eval_iters = 200
    n_embd = 384#32
    n_head = 6#4
    n_layer = 6#3
    dropout = 0.2
    export_model_after = 60 #15 Minuten
elif run == 'small':
    # hyperparameters
    batch_size = 32 # how many independent sequences will we process in parallel?
    block_size = 8 # what is the maximum context length for predictions?
    max_iters = 500001 # 5001
    eval_interval = 100
    learning_rate = 1e-3 # Decrease learning rate because the self attention cannot tolerate higher rates 1e-2
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    #device = 'cpu' # XXX_DEBUG
    eval_iters = 200
    n_embd = 32
    n_head = 4
    n_layer = 3
    dropout = 0.2
    export_model_after = 10#120 
# ---------------------------

print(f"Device: {device}")

torch.manual_seed(1337)

with open('E001.txt', 'r', encoding='utf-8') as f:
    text = f.read()

# # here are all the unique characters that occur in this text
# chars = sorted(list(set(text)))
# vocab_size = len(chars)
# #create a mapping from characters to integers
# stoi = {ch:i for i,ch in enumerate(chars)}
# itos = {i:ch for i,ch in enumerate(chars)}
# encode = lambda s: [stoi[c] for c in s] # encoder: take a string, output a list of integers
# decode = lambda l: ''.join([itos[i] for i in l]) # decoder: take a list of integers, output a string

encoder = tiktoken.get_encoding("r50k_base")
vocab_size = encoder.n_vocab
print(f"Vokabulargröße: {vocab_size}")
# Anpassen Ihrer encode und decode Funktionen
def encode(text):
    return encoder.encode(text)

def decode(token_ids):
    return encoder.decode(token_ids)
    
# Train and test splits
data = torch.tensor(encode(text), dtype=torch.long)
n = int(0.9*len(data)) # first 90% will be train, rest val
train_data = data[:n]
val_data = data[n:]

# data loading
def get_batch(split):
    # generate a small batch of data of inputs x and targets y
    data = train_data if split == 'train' else val_data
    ix = torch.randint(len(data)-block_size, (batch_size,))
    x = torch.stack([data[i:i+block_size] for i in ix])
    y = torch.stack([data[i+1:i+1+block_size] for i in ix])
    x, y = x.to(device), y.to(device)
    return x, y

@torch.no_grad()
def estimate_loss():
    out = {}
    model.eval()
    for split in ['train', 'val']:
        losses = torch.zeros(eval_iters)
        for k in range(eval_iters):
            X, Y = get_batch(split)
            logits, loss = model(X, Y)
            losses[k] = loss.item()
        out[split] = losses.mean()
    model.train()
    return out

class Head(nn.Module):
    """ one head of self-attention """

    def __init__(self, head_size):
        super().__init__()
        self.key = nn.Linear(n_embd, head_size, bias=False)
        self.query = nn.Linear(n_embd, head_size, bias=False)
        self.value = nn.Linear(n_embd, head_size, bias=False)
        self.register_buffer('tril',torch.tril(torch.ones(block_size, block_size)))

        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        B, T, C = x.shape 
        k = self.key(x)   # (B, T, C)
        q = self.query(x) # (B, T, C)
        # compute attention scores ("affinities")
        wei = q @ k.transpose(-2,-1) * C **-0.5 # (B, T, C) @ (B, C, T) -> (B, T, T)
        wei = wei.masked_fill(self.tril[:T,:T] == 0, float('-inf')) # (B, T, T)
        wei = F.softmax(wei, dim=-1) # (B, T, T)
        wei = self.dropout(wei) 
        # perform the weighted aggregation of the values
        v = self.value(x) # (B, T, C)
        out = wei @ v # (B, T, T) @ (B, T, C) -> (B, T, C)
        return out
    
class MultiHeadAttention(nn.Module):
    """ multiple heads of self-attention in parallel"""

    def __init__(self, num_heads, head_size):
        super().__init__()
        self.heads = nn.ModuleList([Head(head_size) for _ in range(num_heads)])
        self.proj = nn.Linear(n_embd, n_embd)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        # return torch.cat([h(x) for h in self.heads], dim=-1)
        out = torch.cat([h(x) for h in self.heads], dim=-1)
        out = self.proj(out)
        return out
    
class FeedForward(nn.Module):
    """ a simple linear layer followed by a non-linearity """

    def __init__(self, n_embd):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(n_embd, 4 * n_embd),
            nn.ReLU(),
            nn.Linear(4 * n_embd, n_embd),
            nn.Dropout(dropout),
        )

    def forward(self, x):
        return self.net(x)
    
class Block(nn.Module):
    """ Transformer block: communication followed by computation """

    def __init__(self, n_embd, n_head):
        # n_embd: embedding dimensions, n_head: the number of heads we'd like
        super().__init__()
        head_size = n_embd // n_head
        self.sa = MultiHeadAttention(n_head, head_size)
        self.ffwd = FeedForward(n_embd)
        self.ln1 = nn.LayerNorm(n_embd)
        self.ln2 = nn.LayerNorm(n_embd)

    def forward(self, x):
        x = x + self.sa(self.ln1(x))
        x = x + self.ffwd(self.ln2(x)) # Das ist nicht dass was im Paper steht
        return x

class GPTLanguageModel(nn.Module):
    
    def __init__(self):
        super().__init__()
        # each token directly reads off the logits for the next token from a lookup table
        self.token_embedding_table = nn.Embedding(vocab_size, n_embd)
        self.position_embedding_table = nn.Embedding(block_size, n_embd)
        #self.sa_head = MultiHeadAttention(num_heads=4, head_size=n_embd//4) #i.e. 4 heads of 8-dimensional self-attention
        #self.ffwd = FeedForward(n_embd)
        # self.blocks = nn.Sequential(
        #     Block(n_embd, n_head = 4),
        #     Block(n_embd, n_head = 4),
        #     Block(n_embd, n_head = 4),
        #     nn.LayerNorm(n_embd)
        # )
        self.blocks = nn.Sequential(*[Block(n_embd, n_head = n_head) for _ in range(n_layer)])
        self.ln_f = nn.LayerNorm(n_embd) # final layer norm
        self.lm_head = nn.Linear(n_embd, vocab_size)
        
    def forward(self, idx, targets=None):
        B, T = idx.shape
        
        # idx and targets are both (B,T) tensor of integers
        tok_emb = self.token_embedding_table(idx) # (B,T,C)
        # 1:01:13
        pos_emb = self.position_embedding_table(torch.arange(T, device=device)) # (T,C)
        x = tok_emb + pos_emb # (B,T,C)
        #x = self.sa_head(x) # (B,T,C)
        #x = self.ffwd(x) # (B,T,C)
        x = self.blocks(x) # (B,T,C)
        logits = self.lm_head(x) # (B,T,vocab_size)
        
        if targets is None:
            loss = None
        else:
            B, T, C = logits.shape
            logits = logits.view(B*T, C)
            targets = targets.view(B*T)
            loss = F.cross_entropy(logits, targets)
        
        return logits, loss
    
    def generate(self, idx, max_new_tokens):
        # idx is (B, T) array of indices in the current context
        for _ in range(max_new_tokens):
            # crop idx to the last block_size tokens
            idx_cond = idx[:, -block_size:]
            # get the predictions
            logits, loss = self(idx_cond)
            # focus only on the last time step
            logits = logits[:, -1, :]
            # apply softmax to get proabilities
            probs = F.softmax(logits, dim=-1) # (B, 1)
            # # Konvertieren Sie den Tensor in float32 für torch.multinomial
            # probs = probs.float()            
            # sample from the distribution
            idx_next = torch.multinomial(probs, num_samples=1) # (B, 2)
            # # Konvertieren Sie den Tensor zurück in float16, falls erforderlich
            # idx_next = idx_next.half()            
            # append sampled index to the running sequence
            idx = torch.cat((idx, idx_next), dim=1) # (B, T+1)
        return idx
    
def generate_and_save_text(current_time):
    # Generate Text
    start_time_generate = time.time()
    context = torch.zeros((1, 1), dtype=torch.long, device=device)
    generated_text = decode(m.generate(context, max_new_tokens=generate_n)[0].tolist())
    print(generated_text)
    end_time_generate = time.time()
    print(f"Generate took {round(end_time_generate - start_time_generate, 3)} Sekunden")
    generated_file_name = f'generierter_text_{current_time}.txt'
    with open(generated_file_name, 'w', encoding='utf-8') as output_file:
        output_file.write(generated_text)

def evaluate_loss():
    start_time_eval = time.time()
    losses = estimate_loss()
    end_time_eval = time.time()
    
    print(f"Eval {iter} took {round(end_time_eval - start_time_eval, 3)} Sekunden")
    print(f"step {iter}: train loss {losses['train']:.4f}, val loss {losses['val']:.4f}")
                   
            
model = GPTLanguageModel()
# # Konvertieren des Modells in float16
# model = model.half()
m = model.to(device)
start_time = time.time()
if load_pretrained_model:
    m.load_state_dict(torch.load(model_weights_path))
else:
    # Überprüfen, ob die Gewichte geladen und das Training fortgesetzt werden sollen
    if continue_training and os.path.exists(model_weights_path):
        m.load_state_dict(torch.load(model_weights_path))
        print(f"Gewichte von {model_weights_path} geladen und Training wird fortgesetzt.")
    else:
        print("Beginne mit neuem Training oder spezifizierte Gewichte nicht gefunden.")

    # Train the model
    # create a PyTorch optimizer
    optimizer = torch.optim.AdamW(model.parameters(), lr=learning_rate)

    
    run_time_step = 0
    start_time_model = time.time()
    for iter in range(max_iters):
        #if run == 'big':
        print(f"Step {iter}", end='\r')
        #every once in a while evaluate the loss on train and val sets
        if iter % eval_interval == 0 and iter > 0 and evaluate_model:
            evaluate_loss()
        start_time_step = time.time()
        # sample a batch of data
        xb, yb = get_batch('train')

        # evaluate the loss
        logits, loss = m(xb, yb)
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        optimizer.step()
        end_time_step = time.time()
        if run_time_step == 0:
            run_time_step = end_time_step - start_time_step
        else:
            run_time_step = 0.9 * run_time_step + 0.1 *(end_time_step - start_time_step)
        #if run == 'big':
        print(f"Step {iter} took {round(run_time_step, 3)} Sekunden", end='\r')
        run_time_model = time.time() - start_time_model
        if run_time_model > export_model_after:
            # Speichern der Modellgewichte 
            print(f"Speichere Modellgewichte bei {iter} Schritten.")
            current_time = datetime.now().strftime("%Y%m%d_%H%M%S")
            if run == 'big':
                model_weights_filename = f'model_weights_big_{current_time}.pth'
            else:
                model_weights_filename = f'model_weights_small_{current_time}.pth'
            model_weights_path = os.path.join(os.getcwd(), model_weights_filename)
            torch.save(m.state_dict(), model_weights_path)

            hyperparameters_path = f'training_info_{current_time}.txt'
            with open(hyperparameters_path, 'w') as f:
                f.write(f"Hyperparameters:\n")
                f.write(f"Batch Size: {batch_size}\n")
                f.write(f"Block Size: {block_size}\n")
                f.write(f"Max Iters: {max_iters}\n")
                # ... Schreiben Sie hier alle weiteren Hyperparameter ...
                f.write(f"Current Iteration: {iter}\n")


            start_time_model = time.time()
            evaluate_loss()
            generate_and_save_text(current_time)

# Endzeit messen
end_time = time.time()

# Evaluieren
if evaluate_model:
    start_time_eval = time.time()
    losses = estimate_loss()
    end_time_eval = time.time()
    print(f"Eval {iter} took {round(end_time_eval - start_time_eval, 3)} Sekunden")
    print(f"step {iter}: train loss {losses['train']:.4f}, val loss {losses['val']:.4f}")    


# generate from the model


#print(decode(m.generate(context, max_new_tokens=generate_n)[0].tolist()))

generate_and_save_text(current_time)

# Laufzeit berechnen
end_time_script = time.time()
laufzeit_script = round(end_time_script - start_time_script, 1)
laufzeit = round(end_time - start_time, 1)

print(f"Device: {device} Laufzeit des Skripts: {laufzeit_script} Sekunden")