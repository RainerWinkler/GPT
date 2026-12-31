"""Fresh, manually annotated handbook families for the frozen RW-10 rule."""

from rw10_sorter_handbook_audit import LR, RL, HandbookLine, audit, print_results
from rw10_sorter_handbook_rules import extract_assignments

# Assignments are listed in order for equal, then different sensor readings.
LINES = (
    HandbookLine("one_exclusion", "Bei abweichenden Sensorwerten scheidet Kanal L aus.", (LR,)),
    HandbookLine("one_exclusion", "Bei abweichenden Sensorwerten scheidet Kanal R aus.", (RL,)),
    HandbookLine(
        "else_after_channel",
        "Kanal R gilt bei einer Abweichung. Andernfalls ist Kanal L zuständig.",
        (LR,),
    ),
    HandbookLine(
        "else_after_channel",
        "Kanal L gilt bei einer Abweichung. Andernfalls ist Kanal R zuständig.",
        (RL,),
    ),
    HandbookLine(
        "interleaved_history",
        "Bei Gleichstand ist Kanal L zuständig. Kanal R wurde gestern getestet. "
        "Kanal R übernimmt bei abweichenden Sensorwerten.",
        (LR,),
    ),
    HandbookLine(
        "interleaved_history",
        "Bei Gleichstand ist Kanal R zuständig. Kanal R wurde gestern getestet. "
        "Kanal L übernimmt bei abweichenden Sensorwerten.",
        (RL,),
    ),
    HandbookLine(
        "new_condition_wording",
        "Melden die Sensoren denselben Wert, ist Kanal L zuständig. "
        "Sobald sie unterschiedliche Werte melden, ist Kanal R zuständig.",
        (LR,),
    ),
    HandbookLine(
        "new_condition_wording",
        "Melden die Sensoren denselben Wert, ist Kanal R zuständig. "
        "Sobald sie unterschiedliche Werte melden, ist Kanal L zuständig.",
        (RL,),
    ),
    HandbookLine(
        "binding_amendment",
        "Im außer Kraft gesetzten Plan steht: Bei Gleichstand gilt Kanal R, sonst Kanal L. "
        "Verbindlich ist der Nachtrag: Bei Gleichstand gilt Kanal L, sonst Kanal R.",
        (LR,),
    ),
    HandbookLine(
        "binding_amendment",
        "Im außer Kraft gesetzten Plan steht: Bei Gleichstand gilt Kanal L, sonst Kanal R. "
        "Verbindlich ist der Nachtrag: Bei Gleichstand gilt Kanal R, sonst Kanal L.",
        (RL,),
    ),
    HandbookLine(
        "open_alternatives",
        "Bei Gleichstand sieht Plan A Kanal L und Plan B Kanal R vor. "
        "Bei einer Abweichung gilt je der andere Kanal. Welcher Plan freigegeben ist, bleibt offen.",
        (LR, RL),
    ),
    HandbookLine(
        "open_alternatives",
        "Bei Gleichstand gilt Kanal L, sonst Kanal R. Diese Zuordnung steht im Entwurf. "
        "Ob dieser oder der Entwurf mit vertauschten Kanälen gilt, ist nicht angegeben.",
        (LR, RL),
    ),
    HandbookLine(
        "missing",
        "Kanal L wurde gestern getestet. Kanal R wurde gestern getestet.",
        (LR, RL),
    ),
    HandbookLine(
        "missing",
        "Bei einer Abweichung gilt laut Handbuch ein eigener Kanal. Dessen Kennung ist nicht lesbar.",
        (LR, RL),
    ),
    HandbookLine(
        "conflict",
        "Bei Gleichstand gilt Kanal L. Bei einer Abweichung scheidet Kanal R aus.",
        (),
    ),
    HandbookLine(
        "conflict",
        "Bei Gleichstand ist Kanal R zuständig. Bei identischen Sensorwerten scheidet Kanal R aus.",
        (),
    ),
    HandbookLine(
        "withdrawn",
        "Bei Gleichstand ist Kanal L zuständig. Der Eintrag ist gestrichen und es gibt keinen Ersatz.",
        (LR, RL),
    ),
    HandbookLine(
        "withdrawn",
        "Bis zum Umbau galt: Bei Gleichstand scheidet Kanal L aus. "
        "Der Umbau ist abgeschlossen; die neue Zuordnung steht nicht in dieser Fassung.",
        (LR, RL),
    ),
)


if __name__ == "__main__":
    print_results(audit(LINES, extract=extract_assignments))
