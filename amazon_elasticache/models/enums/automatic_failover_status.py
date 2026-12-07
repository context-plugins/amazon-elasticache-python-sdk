from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutomaticFailoverStatus(str, Enum):
    """Indicates the status of automatic failover for this Valkey or Redis OSS replication group."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


AutomaticFailoverStatusOrStr: TypeAlias = Annotated[
    AutomaticFailoverStatus | str, open_enum_validator(AutomaticFailoverStatus)
]
