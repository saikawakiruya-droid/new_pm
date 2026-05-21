"""Capability mixins kept independent of the Creature hierarchy."""

from abc import ABC, abstractmethod


class HealCapability(ABC):
    """Capability to restore HP. Lives outside the Creature hierarchy."""

    @abstractmethod
    def heal(self, target: str | None = None) -> str:
        ...


class TransformCapability(ABC):
    """Capability to switch between a normal and a transformed state."""

    transformed: bool

    @abstractmethod
    def transform(self) -> str:
        ...

    @abstractmethod
    def revert(self) -> str:
        ...
