"""Base agent interface for Slay the Spire RL agents."""

from abc import ABC, abstractmethod
import numpy as np


class BaseAgent(ABC):
    """Abstract base class for all StSRL agents."""

    def __init__(self, observation_space, action_space):
        self.observation_space = observation_space
        self.action_space = action_space

    @abstractmethod
    def select_action(self, observation: np.ndarray) -> int:
        """Select an action given an observation.

        Args:
            observation: The current environment observation.

        Returns:
            The chosen action index.
        """

    def learn(self, experience: dict):
        """Update the agent from a collected experience tuple. Optional."""

    def save(self, path: str):
        """Persist agent parameters to disk."""

    def load(self, path: str):
        """Load agent parameters from disk."""


class RandomAgent(BaseAgent):
    """Baseline agent that selects actions uniformly at random."""

    def select_action(self, observation: np.ndarray) -> int:
        return self.action_space.sample()
