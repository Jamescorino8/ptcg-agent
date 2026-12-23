"""Frozen copy of Kaggle's sample random agent, used as the test opponent.

Do not edit. agent/main.py changes as rules are added; this file stays fixed
so every win rate is measured against the same opponent.
"""
import random

from cg.api import Observation, to_observation_class


def agent(obs_dict: dict) -> list[int]:
    """Pick maxCount distinct option indices uniformly at random."""
    obs: Observation = to_observation_class(obs_dict)
    return random.sample(range(len(obs.select.option)), obs.select.maxCount)
