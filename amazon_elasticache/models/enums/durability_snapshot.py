from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DurabilitySnapshot(str, Enum):
    """The durability setting of the cluster when the snapshot was taken. When restoring from this snapshot, the cluster
    uses this durability setting unless overridden in the restore request. For more information, see Durability."""

    DEFAULT = "default"
    ASYNC = "async"
    SYNC = "sync"
    DISABLED = "disabled"

    __str__ = str.__str__


DurabilitySnapshotOrStr: TypeAlias = Annotated[DurabilitySnapshot | str, open_enum_validator(DurabilitySnapshot)]
