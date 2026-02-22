# StSRL — Slay the Spire Reinforcement Learning

A Gymnasium-compatible reinforcement learning environment for [Slay the Spire](https://www.megacrit.com/), implementing the core game mechanics as an RL training ground.

## Overview

StSRL wraps a faithful simulation of Slay the Spire's combat, map traversal, card drafting, and event systems into a standard [Gymnasium](https://gymnasium.farama.org/) interface. This allows RL agents—including those from [Stable-Baselines3](https://stable-baselines3.readthedocs.io/)—to learn policies for navigating and winning the Spire.

## Project Structure

```
stsrl/
├── game/       # Core game simulation engine (combat, map, cards, relics, etc.)
├── gym/        # Gymnasium environment wrapper (sts_env.py)
└── agents/     # RL agent implementations and base classes
```

## Installation

```bash
pip install -e .
```

Or install dependencies directly:

```bash
pip install -r requirements.txt
```

## Quick Start

```python
import gymnasium as gym
from stsrl.gym.sts_env import SlayTheSpireEnv

env = SlayTheSpireEnv()
obs, info = env.reset()

for _ in range(1000):
    action = env.action_space.sample()
    obs, reward, terminated, truncated, info = env.step(action)
    if terminated or truncated:
        obs, info = env.reset()

env.close()
```

## Requirements

- Python 3.9+
- PyTorch
- Gymnasium
- Stable-Baselines3
- NumPy

## License

MIT
