"""Generate text examples and render observations from a small simulated world."""

import json
from collections.abc import Iterator
from dataclasses import dataclass
from itertools import product
from typing import Literal


Side = Literal["links", "rechts"]
Place = Literal["links", "rechts", "mitte"]
Evidence = Literal["sehen", "sprache", "schütteln", "keine"]
SIDES: tuple[Side, ...] = ("links", "rechts")
EVIDENCE: tuple[Evidence, ...] = ("sehen", "sprache", "schütteln", "keine")
COLORS = {"rot": "#d64841", "blau": "#2675ca", "grün": "#3a8b53"}
BOX = {"links": "linke Schachtel", "rechts": "rechte Schachtel"}
WHERE = {"links": "in der linken Schachtel", "rechts": "in der rechten Schachtel", "mitte": "auf dem Tisch"}
INTRO = "Auf dem Tisch stehen zwei Schachteln. Der Ball kommt im Laufe der Szene in eine davon."
VOICES = (
    ("Mama", "Ich lege den Ball in die {box}.", "Ich räume den Ball jetzt ein."),
    ("Papa", "Der Ball kommt in die {box}.", "Der Ball kommt in eine Schachtel."),
    ("Oma", "Schau, ich packe den Ball in die {box}.", "So, ich packe den Ball weg."),
)
QUESTIONS = ("Wo ist der Ball jetzt?", "In welcher Schachtel ist der Ball?")
UNKNOWN = "Das kann ich noch nicht sicher sagen."


@dataclass(frozen=True)
class View:
    lids_closed: bool
    ball: tuple[Place, str] | None

    def describe(self) -> str:
        lids = "geschlossen" if self.lids_closed else "offen"
        sentence = f"Beide Schachteln sind {lids}."
        if self.ball is None:
            return f"{sentence} Der Ball ist nicht zu sehen."
        place, color = self.ball
        return f"{sentence} Ein {color}er Ball liegt {WHERE[place]}."


@dataclass(frozen=True)
class World:
    color: str
    place: Place = "mitte"
    lids_closed: bool = False

    def see(self) -> View:
        ball = None if self.lids_closed and self.place in SIDES else (self.place, self.color)
        return View(self.lids_closed, ball)

    def shake(self, side: Side) -> tuple[str, str]:
        if not self.lids_closed:
            raise ValueError("Zum Schütteln müssen die Schachteln geschlossen sein.")
        if self.place == side:
            return "Es klopft in der Schachtel.", "Ich spüre einen Stoß von innen."
        return "Es bleibt still.", "Ich spüre keinen Stoß von innen."


@dataclass(frozen=True)
class Frame:
    view: View | None
    speech: str = ""
    action: str = ""
    sound: str = ""
    touch: str = ""

    def describe(self) -> str:
        view = self.view.describe() if self.view is not None else "Ich schaue gerade weg."
        parts = [f"Sehen: {view}"]
        channels = (
            ("Stimme", self.speech), ("Handlung", self.action),
            ("Geräusch", self.sound), ("Tasten", self.touch),
        )
        for label, value in channels:
            if value:
                parts.append(f"{label}: {value}")
        return "\n".join(parts)


def observe(
    color: str, side: Side, evidence: Evidence, voice: int, shake_side: Side = "links"
) -> tuple[Frame, ...]:
    """Project a placement episode onto the channels available to the child."""
    start = World(color)
    placed = World(color, side)
    closed = World(color, placed.place, lids_closed=True)
    person, specific, general = VOICES[voice]
    utterance = specific.format(box=BOX[side]) if evidence == "sprache" else general
    frames = (
        Frame(start.see()),
        Frame(placed.see() if evidence == "sehen" else None, speech=f"{person}: {utterance}"),
        Frame(closed.see()),
    )
    if evidence == "schütteln":
        sound, touch = closed.shake(shake_side)
        frames += (Frame(
            closed.see(),
            action=f"Ich schüttle die {BOX[shake_side]}.",
            sound=sound,
            touch=touch,
        ),)
    return frames


def make_example(
    color: str, side: Side, evidence: Evidence, voice: int, question: str,
    shake_side: Side = "links",
) -> dict[str, str]:
    frames = observe(color, side, evidence, voice, shake_side)
    possible = [
        candidate for candidate in SIDES
        if observe(color, candidate, evidence, voice, shake_side) == frames
    ]
    prompt = "\n\n".join([INTRO, *(frame.describe() for frame in frames), f"Frage: {question}"])
    answer = UNKNOWN
    if len(possible) == 1:
        location = WHERE[possible[0]]
        answer = f"{location[0].upper()}{location[1:]}."
    return {"prompt": prompt, "completion": answer}


def examples() -> Iterator[dict[str, str]]:
    """Enumerate distinct text pairs, keeping every wording in every condition."""
    seen = set()
    for color, side, evidence, voice, question, shake_side in product(
        COLORS, SIDES, EVIDENCE, range(len(VOICES)), QUESTIONS, SIDES
    ):
        pair = make_example(color, side, evidence, voice, question, shake_side)
        key = pair["prompt"], pair["completion"]
        if key not in seen:
            seen.add(key)
            yield pair


def render(view: View):
    """Draw only the visible features of a frame into a small RGB image."""
    from PIL import Image, ImageDraw

    image = Image.new("RGB", (128, 80), "#fcf5e8")
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 62, 127, 79), fill="#b99470")
    x_positions = {"links": 29, "mitte": 64, "rechts": 99}
    for side in SIDES:
        x = x_positions[side]
        draw.rectangle((x - 19, 34, x + 19, 61), fill="#926754", outline="#533c32", width=2)
        if view.lids_closed:
            draw.rectangle((x - 21, 31, x + 21, 39), fill="#6f4a3e", outline="#533c32")
        else:
            draw.rectangle((x - 15, 38, x + 15, 57), fill="#e9c7a6")
    if view.ball is not None:
        place, color = view.ball
        x = x_positions[place]
        y = 55 if place == "mitte" else 48
        draw.ellipse((x - 6, y - 6, x + 6, y + 6), fill=COLORS[color], outline="#333333")
    return image


if __name__ == "__main__":
    for example in examples():
        print(json.dumps(example, ensure_ascii=False))
