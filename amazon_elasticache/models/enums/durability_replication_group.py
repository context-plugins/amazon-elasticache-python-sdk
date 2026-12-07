from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DurabilityReplicationGroup(str, Enum):
    """The durability setting of the replication group. For more information, see Durability."""

    DEFAULT = "default"
    ASYNC = "async"
    SYNC = "sync"
    DISABLED = "disabled"

    __str__ = str.__str__


DurabilityReplicationGroupOrStr: TypeAlias = Annotated[
    DurabilityReplicationGroup | str, open_enum_validator(DurabilityReplicationGroup)
]
