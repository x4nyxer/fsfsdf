from aerodynamics_generator import AerodynamicsGenerator
from abstract_generator import AbstractGenerator

GENERATOR_TYPES = {
    'default': AerodynamicsGenerator
}

def get_generator(data: tuple) -> AbstractGenerator:
    return GENERATOR_TYPES[data['type']](data['params'])