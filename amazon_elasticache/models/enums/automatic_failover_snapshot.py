from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutomaticFailoverSnapshot(str, Enum):
    """Indicates the status of automatic failover for the source Valkey or Redis OSS replication group."""

    ENABLED = "enabled"
    DISABLED = "disabled"
    ENABLING = "enabling"
    DISABLING = "disabling"

    __str__ = str.__str__


AutomaticFailoverSnapshotOrStr: TypeAlias = Annotated[
    AutomaticFailoverSnapshot | str, open_enum_validator(AutomaticFailoverSnapshot)
]
