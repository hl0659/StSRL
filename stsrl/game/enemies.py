"""Enemy entities for Slay the Spire simulation."""

import random
from enum import Enum


class Intent(Enum):
    ATTACK = "attack"
    DEFEND = "defend"
    BUFF = "buff"
    DEBUFF = "debuff"
    UNKNOWN = "unknown"


class Enemy:
    """Base class for all enemies."""

    def __init__(self, name: str, max_hp: int):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.block = 0
        self.buffs: dict[str, int] = {}
        self.intent: Intent = Intent.UNKNOWN
        self.attack_damage: int = 0

    def start_combat(self):
        self.block = 0
        self.buffs = {}
        self._set_intent()

    def _set_intent(self):
        """Choose the next action. Override in subclasses for specific AI."""
        self.intent = Intent.ATTACK
        self.attack_damage = random.randint(6, 12)

    def take_action(self, player):
        """Execute the current intent against the player."""
        if self.intent == Intent.ATTACK:
            player.take_damage(self.attack_damage)
        elif self.intent == Intent.DEFEND:
            self.block += 8
        self._set_intent()

    def take_damage(self, amount: int):
        absorbed = min(self.block, amount)
        self.block -= absorbed
        self.hp -= max(0, amount - absorbed)
        self.hp = max(0, self.hp)

    def is_alive(self) -> bool:
        return self.hp > 0

    def __repr__(self):
        return f"{self.name}(hp={self.hp}/{self.max_hp})"


class JawWorm(Enemy):
    def __init__(self):
        super().__init__("Jaw Worm", max_hp=random.randint(40, 44))


class Cultist(Enemy):
    def __init__(self):
        super().__init__("Cultist", max_hp=random.randint(48, 54))

    def _set_intent(self):
        if not self.buffs:
            self.intent = Intent.BUFF
            self.attack_damage = 0
        else:
            self.intent = Intent.ATTACK
            self.attack_damage = 6 + self.buffs.get("ritual", 0)

    def take_action(self, player):
        if self.intent == Intent.BUFF:
            self.buffs["ritual"] = self.buffs.get("ritual", 0) + 3
        elif self.intent == Intent.ATTACK:
            player.take_damage(self.attack_damage)
        self._set_intent()
