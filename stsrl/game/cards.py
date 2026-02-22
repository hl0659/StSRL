"""Card definitions and effects for Slay the Spire simulation."""

from enum import Enum


class CardType(Enum):
    ATTACK = "attack"
    SKILL = "skill"
    POWER = "power"
    STATUS = "status"
    CURSE = "curse"


class CardRarity(Enum):
    BASIC = "basic"
    COMMON = "common"
    UNCOMMON = "uncommon"
    RARE = "rare"


class Card:
    """Base class for all cards."""

    def __init__(
        self,
        name: str,
        card_type: CardType,
        rarity: CardRarity,
        cost: int,
        description: str = "",
    ):
        self.name = name
        self.card_type = card_type
        self.rarity = rarity
        self.cost = cost
        self.description = description
        self.upgraded = False

    def can_play(self, player) -> bool:
        return player.energy >= self.cost

    def play(self, player, targets: list):
        """Apply card effect. Override in subclasses."""
        raise NotImplementedError

    def __repr__(self):
        plus = "+" if self.upgraded else ""
        return f"{self.name}{plus}({self.cost})"


# ------------------------------------------------------------------
# Ironclad starter cards
# ------------------------------------------------------------------

class Strike(Card):
    def __init__(self):
        super().__init__("Strike", CardType.ATTACK, CardRarity.BASIC, cost=1, description="Deal 6 damage.")

    def play(self, player, targets: list):
        player.energy -= self.cost
        damage = 9 if self.upgraded else 6
        for target in targets:
            target.take_damage(damage)


class Defend(Card):
    def __init__(self):
        super().__init__("Defend", CardType.SKILL, CardRarity.BASIC, cost=1, description="Gain 5 Block.")

    def play(self, player, targets: list):
        player.energy -= self.cost
        block = 8 if self.upgraded else 5
        player.gain_block(block)


class Bash(Card):
    def __init__(self):
        super().__init__("Bash", CardType.ATTACK, CardRarity.BASIC, cost=2, description="Deal 8 damage. Apply 2 Vulnerable.")

    def play(self, player, targets: list):
        player.energy -= self.cost
        damage = 10 if self.upgraded else 8
        vulnerable = 3 if self.upgraded else 2
        for target in targets:
            target.take_damage(damage)
            target.buffs["vulnerable"] = target.buffs.get("vulnerable", 0) + vulnerable


def starter_deck() -> list[Card]:
    """Return the default Ironclad starter deck."""
    return [Strike() for _ in range(5)] + [Defend() for _ in range(4)] + [Bash()]
