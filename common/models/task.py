from dataclasses import dataclass
from rococo.models import VersionedModel

@dataclass
class Task(VersionedModel):
    """A task model."""

    name: str = None
    person_id: str = None
    is_completed: bool = False