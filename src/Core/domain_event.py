"""
DomainEvent base definition.
Represents a technology-independent, immutable record of state transition.
"""

from dataclasses import dataclass, field
from datetime import datetime
import uuid


@dataclass(frozen=True)
class DomainEvent:
    """
    Immutable domain event detailing an occurrence inside the platform boundaries.
    """
    event_id: uuid.UUID = field(default_factory=uuid.uuid4)
    occurred_on: datetime = field(default_factory=datetime.utcnow)
