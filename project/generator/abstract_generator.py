from abc import ABC, abstractmethod
from typing import Tuple, Any
import numpy as np


class AbstractGenerator(ABC):
    def __init__(self, params: Tuple[str, Any]) -> None:
        self.params = {}

        constants = params['constants']
        for key, value in constants:
            self.params[key] = value

        random_vars = params['random_variables']
        for key, var_config in random_vars:
            self.params[key] = self._init_random_var(var_config)
    
    def _init_random_var(self, var_config):
        dist = var_config['distribution']
        if dist == 'uniform':
            min_uniform = var_config['min']
            max_uniform = var_config['max']

            return np.random.uniform(min_uniform, max_uniform)
        elif dist == 'normal':
            loc = var_config['loc']
            scale = var_config['scale']

            return np.random.normal(loc=loc, scale=scale)
        else:
            raise ValueError(f"Undefined distribution: {dist}")
    
    @abstractmethod
    def generate(self):
        pass