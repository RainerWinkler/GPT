"""Audit the visible inputs for a small RW-10 sorting track learning pilot."""

import re
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass
from itertools import product

from rw10_sorter_method_cases import Context, Split, choose_probe, conclude, worlds
from rw10_sorter_method_text import conclusion_prompt, probe_prompt
from rw10_sorter_protocol import Style

STYLES: tuple[Style, ...] = ("fields", "sentences")
OMISSIONS = {"no_handbook": {"handbook": False}, "no_sensors": {"sensors": False}}
BYTE_COUNT = 256


@dataclass(frozen=True)
class Example:
    split: Split
    style: Style
    arm: str
    prompt: str
    answer: str

    @property
    def phase(self) -> str:
        return "probe" if self.arm in {"probe", *OMISSIONS} else "conclusion"


def examples() -> Iterator[Example]:
    for world, style in product(worlds(), STYLES):
        context = world.context
        target = choose_probe(context)
        other = "R" if target == "L" else "L"
        label = f"PROBE {target}"
        yield Example(context.split, style, "probe", probe_prompt(context, style), label)
        for arm, visibility in OMISSIONS.items():
            yield Example(context.split, style, arm, probe_prompt(context, style, **visibility), label)
        for arm, channel, reading in (
            ("target_reading", target, world.read(target)),
            ("target_outage", target, None),
            ("other_reading", other, world.read(other)),
        ):
            prompt = conclusion_prompt(context, channel, reading, style)
            yield Example(context.split, style, arm, prompt, conclude(context, channel, reading))


def lexemes(text: str) -> list[str]:
    return re.findall(r"\w+|\s+|[^\w\s]", text)


class Tokenizer:
    """Use fitted units and a disjoint range for literal UTF-8 bytes."""

    def __init__(self, split_units: Callable[[str], list[str]], train: Iterable[str]):
        self.split_units = split_units
        self.units = sorted({unit for text in train for unit in split_units(text)})
        self.unit_ids = {unit: index for index, unit in enumerate(self.units, BYTE_COUNT)}

    def encode(self, text: str) -> tuple[int, ...]:
        tokens = []
        for unit in self.split_units(text):
            if unit in self.unit_ids:
                tokens.append(self.unit_ids[unit])
            else:
                tokens.extend(unit.encode("utf-8"))
        return tuple(tokens)

    def decode(self, tokens: tuple[int, ...]) -> str:
        data = bytearray()
        for token in tokens:
            if token < BYTE_COUNT:
                data.append(token)
            else:
                data.extend(self.units[token - BYTE_COUNT].encode("utf-8"))
        return data.decode("utf-8")


def audit_views(rows: tuple[Example, ...], encode: Callable[[str], object]) -> None:
    views = defaultdict(set)
    labels = defaultdict(set)
    for row in rows:
        arm = row.arm if row.arm in OMISSIONS else "complete"
        key = (row.phase, encode(row.prompt))
        views[row.split, arm].add(key)
        if arm == "complete":
            labels[row.split, key].add(row.answer)
    assert all(len(answers) == 1 for answers in labels.values()), "Conflicting complete labels"
    arms = ("complete", *OMISSIONS)
    for train_arm, dev_arm in product(arms, repeat=2):
        overlap = views["train", train_arm] & views["dev", dev_arm]
        expected = 4 if train_arm == dev_arm == "no_sensors" else 0
        assert len(overlap) == expected, (train_arm, dev_arm, len(overlap), expected)


def audit_pairs() -> None:
    contexts = {world.context for world in worlds()}
    counts = Counter()
    for context in contexts:
        if context.rule == "gleich":
            partner = Context("verschieden", context.first, context.second)
            assert partner in contexts and context.split == partner.split
            counts[context.split, "rule"] += 1
        if context.first == context.second and context.first in ("hell", "dunkel"):
            partner = Context(context.rule, context.first, "mittel")
            assert partner in contexts and context.split == partner.split
            counts[context.split, "sensor"] += 1
    assert counts == {("train", "rule"): 6, ("dev", "rule"): 3,
                      ("train", "sensor"): 2, ("dev", "sensor"): 2}
    print("Unique probe pairs per style (rule, sensor): train=(6, 2), dev=(3, 2)")


def audit_tokens(rows: tuple[Example, ...], complete: set[Example], tokenizer: Tokenizer) -> bool:
    encoded = {row.prompt: tokenizer.encode(row.prompt) for row in rows}
    for prompt, tokens in encoded.items():
        assert tokenizer.decode(tokens) == prompt, repr(prompt)
    audit_views(rows, encoded.__getitem__)
    print("  token cross-split check: only 4 no-sensors control inputs overlap")
    seen = {token for row in complete if row.split == "train" for token in encoded[row.prompt]}
    print(f"  fitted_units={len(tokenizer.units)} train_ids_seen={len(seen)}")
    for split, style, phase in product(("train", "dev"), STYLES, ("probe", "conclusion")):
        inputs = [encoded[row.prompt] for row in complete
                  if (row.split, row.style, row.phase) == (split, style, phase)]
        lengths = [len(tokens) for tokens in inputs]
        unseen = sum(not seen.issuperset(tokens) for tokens in inputs)
        over_256 = sum(length > 256 for length in lengths)
        print(f"  {split} {style} {phase}: n={len(inputs)} tokens={min(lengths)}..{max(lengths)} "
              f"unseen_id_inputs={unseen} over_256={over_256}")
    dev = {row.prompt for row in rows if row.split == "dev"}
    new_units = sorted({unit for prompt in dev for unit in tokenizer.split_units(prompt)}
                       - tokenizer.unit_ids.keys())
    unseen_ids = sorted({token for prompt in dev for token in encoded[prompt]} - seen)
    print(f"  dev_new_units={new_units} dev_unseen_ids={unseen_ids}")
    return not unseen_ids and max(len(tokens) for tokens in encoded.values()) <= 384


def main() -> None:
    rows = tuple(examples())
    audit_views(rows, lambda prompt: prompt)
    print("Text cross-split check: only 4 no-sensors control inputs overlap")
    complete = {row for row in rows if row.arm not in OMISSIONS}
    for split, style in product(("train", "dev"), STYLES):
        raw = Counter(row.arm for row in rows if (row.split, row.style) == (split, style))
        unique = Counter(row.arm for row in complete if (row.split, row.style) == (split, style))
        contexts = 12 if split == "train" else 6
        assert all(count == contexts * 4 for count in raw.values())
        assert unique == {"probe": contexts, "target_outage": contexts,
                          "target_reading": 2 * contexts, "other_reading": 2 * contexts}
        print(f"{split} {style}: raw_per_arm={contexts * 4} unique_complete={dict(sorted(unique.items()))}")
    audit_pairs()
    eligible_tokenizers = []
    for name, split_units in (("lexemes", lexemes), ("characters", list)):
        tokenizer = Tokenizer(split_units, (row.prompt for row in complete if row.split == "train"))
        print(name)
        eligible = audit_tokens(rows, complete, tokenizer)
        print(f"  pilot_eligible={eligible}")
        if eligible:
            eligible_tokenizers.append(name)
    assert eligible_tokenizers, "No tokenizer covers Dev with observed IDs in 384 positions"


if __name__ == "__main__":
    main()
