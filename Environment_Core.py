from __future__ import annotations

import gym
import numpy as np
from typing import Dict, Tuple


class CEEnv(gym.Env):
    """Cloud-Edge Continuum Simulation Environment."""

    metadata = {"render.modes": ["human"]}

    def __init__(
        self,
        microservice_config: Dict,  # Invocation graph
        profiling_data: Dict,       # Execution times
        num_nodes: int,
        num_pods: int
    ):
        self.microservice_config = microservice_config
        self.profiling_data = profiling_data
        self.num_nodes = num_nodes
        self.num_pods = num_pods
        self.state = None

        # Define action and observation spaces as placeholders.
        self.action_space = gym.spaces.Tuple(
            (gym.spaces.Discrete(num_nodes), gym.spaces.Discrete(num_pods))
        )
        self.observation_space = gym.spaces.Box(
            low=0.0,
            high=1.0,
            shape=(num_nodes + num_pods,),
            dtype=np.float32,
        )

    def reset(self) -> np.ndarray:
        """Reset environment to initial state."""
        self.state = np.zeros(self.observation_space.shape, dtype=np.float32)
        return self.state

    def step(self, action: Tuple[int, int]) -> Tuple[np.ndarray, float, bool, Dict]:
        """Execute one rescheduling action."""
        if self.state is None:
            raise RuntimeError("Call reset() before step().")

        node_index, pod_index = action
        node_index = int(node_index)
        pod_index = int(pod_index)

        reward = 0.0
        done = False
        info: Dict = {}

        # Placeholder update to the state.
        self.state[node_index % self.state.shape[0]] = 1.0

        return self.state, reward, done, info

    def render(self, mode="human") -> None:
        print("CEEnv state:", self.state)
