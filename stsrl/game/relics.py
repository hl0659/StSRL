"""Relic definitions and effects for Slay the Spire simulation."""


class Relic:
    """Base class for all relics."""

    def __init__(self, name: str, description: str = ""):
        self.name = name
        self.description = description

    def on_combat_start(self, player):
        pass

    def on_turn_start(self, player):
        pass

    def on_card_played(self, player, card, targets):
        pass

    def on_combat_end(self, player):
        pass

    def __repr__(self):
        return f"Relic({self.name})"


class BurningBlood(Relic):
    """Ironclad starting relic: heal 6 HP at the end of each combat."""

    def __init__(self):
        super().__init__("Burning Blood", "At the end of combat, heal 6 HP.")

    def on_combat_end(self, player):
        player.heal(6)


class Anchor(Relic):
    """Start each combat with 10 Block."""

    def __init__(self):
        super().__init__("Anchor", "Start each combat with 10 Block.")

    def on_combat_start(self, player):
        player.gain_block(10)


class BagOfPrep(Relic):
    """Draw 2 additional cards at the start of your first turn each combat."""

    def __init__(self):
        super().__init__("Bag of Prep", "Draw 2 additional cards at the start of your first turn.")
        self._triggered = False

    def on_combat_start(self, player):
        self._triggered = False

    def on_turn_start(self, player):
        if not self._triggered:
            player.draw_cards(2)
            self._triggered = True
