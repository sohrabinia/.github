"""
DDD Base contracts for the RG_V3 Platform.
Provides technology-independent representation of entities and aggregate roots.
"""

from abc import ABC, abstractmethod
from typing import Any


class IEntity(ABC):
    """
    Interface for domain entities that possess a unique identity.
    """

    @property
    @abstractmethod
    def id(self) -> Any:
        """
        Unique identifier of the Entity.
        """
        pass

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, IEntity):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)


class IAggregateRoot(IEntity, ABC):
    """
    Interface representing the aggregate root of a domain bounded context.
    """
    pass
