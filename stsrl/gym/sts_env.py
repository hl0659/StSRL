"""Gymnasium environment wrapper for Slay the Spire."""

import numpy as np
import gymnasium as gym
from gymnasium import spaces

from stsrl.game.player import Player
from stsrl.game.cards import starter_deck
from stsrl.game.enemies import JawWorm, Cultist
from stsrl.game.combat import CombatManager
from stsrl.game.relics import BurningBlood


class SlayTheSpireEnv(gym.Env):
    """
    A Gymnasium environment wrapping a simplified Slay the Spire combat.

    Observation:
        A flat vector encoding player state (hp, block, energy) and enemy state.

    Action:
        Discrete: 0..HAND_SIZE-1 = play card i targeting first enemy
                  HAND_SIZE = end turn
    """

    metadata = {"render_modes": ["ansi"]}

    # Observation dimensions
    _PLAYER_OBS = 3    # hp, block, energy
    _ENEMY_OBS = 3     # hp, block, intent (one enemy for now)
    _HAND_OBS = 10     # up to 10 card cost slots
    OBS_SIZE = _PLAYER_OBS + _ENEMY_OBS + _HAND_OBS

    MAX_ACTIONS = 11   # 10 hand slots + end turn

    def __init__(self, render_mode=None):
        super().__init__()
        self.render_mode = render_mode

        self.observation_space = spaces.Box(
            low=0.0,
            high=1.0,
            shape=(self.OBS_SIZE,),
            dtype=np.float32,
        )
        self.action_space = spaces.Discrete(self.MAX_ACTIONS)

        self._player = None
        self._enemies = None
        self._combat = None

    # ------------------------------------------------------------------
    # Gymnasium API
    # ------------------------------------------------------------------

    def reset(self, *, seed=None, options=None):
        super().reset(seed=seed)

        self._player = Player(max_hp=80)
        self._player.deck = starter_deck()
        self._player.buffs = {}
        self._relics = [BurningBlood()]

        self._enemies = [JawWorm(), Cultist()]
        self._combat = CombatManager(self._player, self._enemies)
        self._combat.start_combat()
        for relic in self._relics:
            relic.on_combat_start(self._player)
        self._combat.start_player_turn()
        for relic in self._relics:
            relic.on_turn_start(self._player)

        obs = self._get_obs()
        info = self._get_info()
        return obs, info

    def step(self, action: int):
        assert self.action_space.contains(action), f"Invalid action: {action}"

        end_turn_action = len(self._player.hand)

        if action == self.MAX_ACTIONS - 1 or action >= end_turn_action:
            # End turn
            self._combat.end_player_turn()
            if not self._combat.is_over():
                self._combat.start_player_turn()
                for relic in self._relics:
                    relic.on_turn_start(self._player)
        else:
            # Play card at index `action` targeting first alive enemy
            if action < len(self._player.hand):
                card = self._player.hand[action]
                alive_enemies = [e for e in self._enemies if e.is_alive()]
                if card.can_play(self._player) and alive_enemies:
                    card.play(self._player, [alive_enemies[0]])
                    self._player.hand.pop(action)

        terminated = self._combat.is_over()
        reward = self._compute_reward(terminated)

        if terminated:
            for relic in self._relics:
                relic.on_combat_end(self._player)

        obs = self._get_obs()
        info = self._get_info()
        return obs, reward, terminated, False, info

    def render(self):
        if self.render_mode == "ansi":
            lines = [
                f"Player: HP={self._player.hp}/{self._player.max_hp}  Block={self._player.block}  Energy={self._player.energy}",
                f"Hand: {self._player.hand}",
                f"Enemies: {self._enemies}",
            ]
            return "\n".join(lines)

    def close(self):
        pass

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _get_obs(self) -> np.ndarray:
        p = self._player
        player_obs = [
            p.hp / p.max_hp,
            p.block / 100.0,
            p.energy / p.MAX_ENERGY,
        ]

        first_enemy = self._enemies[0] if self._enemies else None
        if first_enemy:
            enemy_obs = [
                first_enemy.hp / first_enemy.max_hp,
                first_enemy.block / 100.0,
                0.0,  # intent placeholder
            ]
        else:
            enemy_obs = [0.0, 0.0, 0.0]

        hand_obs = [0.0] * self._HAND_OBS
        for i, card in enumerate(p.hand[: self._HAND_OBS]):
            hand_obs[i] = card.cost / 3.0

        return np.array(player_obs + enemy_obs + hand_obs, dtype=np.float32)

    def _get_info(self) -> dict:
        return {
            "player_hp": self._player.hp,
            "enemies_alive": sum(1 for e in self._enemies if e.is_alive()),
            "turn": self._combat.turn,
        }

    def _compute_reward(self, terminated: bool) -> float:
        if not terminated:
            return 0.0
        if self._combat.player_won():
            return 1.0 + (self._player.hp / self._player.max_hp)
        return -1.0
