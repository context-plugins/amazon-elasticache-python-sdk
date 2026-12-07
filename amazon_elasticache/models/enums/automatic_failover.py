from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutomaticFailover(str, Enum):
    """Indicates the status of automatic failover for this Valkey or Redis OSS replication group."""

    ENABLED = "enabled"
    DISABLED = "disabled"
    ENABLING = "enabling"
    DISABLING = "disabling"

    __str__ = str.__str__


AutomaticFailoverOrStr: TypeAlias = Annotated[AutomaticFailover | str, open_enum_validator(AutomaticFailover)]
