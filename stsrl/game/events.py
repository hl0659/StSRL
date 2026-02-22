"""Event (? node) definitions for Slay the Spire simulation."""

import random


class EventChoice:
    """A single choice presented during an event."""

    def __init__(self, description: str, effect):
        self.description = description
        self.effect = effect  # Callable[[player], None]

    def apply(self, player):
        self.effect(player)


class Event:
    """Base class for Slay the Spire events."""

    def __init__(self, name: str, description: str, choices: list[EventChoice]):
        self.name = name
        self.description = description
        self.choices = choices

    def choose(self, player, choice_index: int):
        if 0 <= choice_index < len(self.choices):
            self.choices[choice_index].apply(player)

    def __repr__(self):
        return f"Event({self.name})"


# ------------------------------------------------------------------
# Example events
# ------------------------------------------------------------------

def big_fish() -> Event:
    """Big Fish event: banana, donut, or box."""
    return Event(
        name="Big Fish",
        description="A large fish offers you a gift.",
        choices=[
            EventChoice("Take the Banana (+10 HP)", lambda p: p.heal(10)),
            EventChoice("Take the Donut (+1 Max HP)", lambda p: setattr(p, "max_hp", p.max_hp + 1)),
            EventChoice("Take the Box (gain a Relic, lose 10 HP)", lambda p: p.take_damage(10)),
        ],
    )


def the_cleric() -> Event:
    """The Cleric event: heal or remove a card."""
    return Event(
        name="The Cleric",
        description="A cleric offers services for gold.",
        choices=[
            EventChoice("Heal (35 gold, +25% max HP)", lambda p: (p.heal(int(p.max_hp * 0.25)), setattr(p, "gold", p.gold - 35))),
            EventChoice("Leave", lambda p: None),
        ],
    )


ALL_EVENTS = [big_fish, the_cleric]


def random_event() -> Event:
    return random.choice(ALL_EVENTS)()
