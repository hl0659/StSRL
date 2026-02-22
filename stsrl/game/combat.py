"""Combat system for Slay the Spire simulation."""


class CombatManager:
    """Manages a single combat encounter between the player and enemies."""

    def __init__(self, player, enemies):
        self.player = player
        self.enemies = enemies
        self.turn = 0

    def start_combat(self):
        """Initialize combat state."""
        self.turn = 0
        self.player.start_combat()
        for enemy in self.enemies:
            enemy.start_combat()

    def start_player_turn(self):
        """Begin the player's turn: draw cards and restore energy."""
        self.player.start_turn()

    def end_player_turn(self):
        """End the player's turn: discard hand, enemies act."""
        self.player.end_turn()
        self._run_enemy_turn()
        self.turn += 1

    def _run_enemy_turn(self):
        """Execute each living enemy's intent."""
        for enemy in self.enemies:
            if enemy.is_alive():
                enemy.take_action(self.player)

    def is_over(self):
        """Return True if combat has ended (player dead or all enemies dead)."""
        return not self.player.is_alive() or all(not e.is_alive() for e in self.enemies)

    def player_won(self):
        """Return True if the player won the combat."""
        return self.player.is_alive() and all(not e.is_alive() for e in self.enemies)
