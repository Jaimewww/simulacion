from dataclasses import dataclass
from typing import Protocol

import numpy as np
from numpy.typing import NDArray


class Distribution(Protocol):
    def inverse(self, uniforms: NDArray[np.float64]) -> NDArray[np.float64]: ...

    def density(self, points: NDArray[np.float64]) -> NDArray[np.float64]: ...


class Uniform:
    def inverse(self, uniforms):
        return uniforms

    def density(self, points):
        return np.where((points >= 0) & (points <= 1), 1.0, 0.0)


@dataclass(frozen=True)
class Exponential:
    rate: float

    def __post_init__(self):
        if self.rate <= 0:
            raise ValueError("La tasa debe ser mayor que cero.")

    def inverse(self, uniforms):
        return -np.log1p(-uniforms) / self.rate

    def density(self, points):
        return np.where(points >= 0, self.rate * np.exp(-self.rate * points), 0.0)

    @property
    def mean(self):
        return 1 / self.rate

    @property
    def variance(self):
        return 1 / self.rate**2


def sample(uniforms: NDArray[np.float64], distribution: Distribution) -> NDArray[np.float64]:
    return distribution.inverse(uniforms)
