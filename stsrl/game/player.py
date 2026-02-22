"""Player character simulation."""

import random
from collections import deque


class Player:
    """Represents the player character."""

    HAND_SIZE = 5
    MAX_ENERGY = 3

    def __init__(self, max_hp: int = 80):
        self.max_hp = max_hp
        self.hp = max_hp
        self.block = 0
        self.energy = self.MAX_ENERGY
        self.gold = 99

        # Card piles
        self.deck: list = []
        self.hand: list = []
        self.draw_pile: deque = deque()
        self.discard_pile: list = []
        self.exhaust_pile: list = []

        # Buffs / debuffs
        self.buffs: dict[str, int] = {}

    # ------------------------------------------------------------------
    # Combat lifecycle
    # ------------------------------------------------------------------

    def start_combat(self):
        self.block = 0
        self.buffs = {}
        self.draw_pile = deque(self.deck)
        random.shuffle(self.draw_pile)
        self.hand = []
        self.discard_pile = []

    def start_turn(self):
        self.block = 0
        self.energy = self.MAX_ENERGY
        self.draw_cards(self.HAND_SIZE)

    def end_turn(self):
        self.discard_pile.extend(self.hand)
        self.hand = []

    # ------------------------------------------------------------------
    # Card management
    # ------------------------------------------------------------------

    def draw_cards(self, count: int):
        for _ in range(count):
            if not self.draw_pile:
                self._reshuffle()
            if self.draw_pile:
                self.hand.append(self.draw_pile.popleft())

    def _reshuffle(self):
        random.shuffle(self.discard_pile)
        self.draw_pile = deque(self.discard_pile)
        self.discard_pile = []

    # ------------------------------------------------------------------
    # Combat actions
    # ------------------------------------------------------------------

    def take_damage(self, amount: int):
        absorbed = min(self.block, amount)
        self.block -= absorbed
        self.hp -= max(0, amount - absorbed)
        self.hp = max(0, self.hp)

    def gain_block(self, amount: int):
        self.block += amount

    def heal(self, amount: int):
        self.hp = min(self.max_hp, self.hp + amount)

    def is_alive(self) -> bool:
        return self.hp > 0
