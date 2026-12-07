from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClusterMode(str, Enum):
    """Enabled or Disabled. To modify cluster mode from Disabled to Enabled, you must first set the cluster mode to
    Compatible. Compatible mode allows your Valkey or Redis OSS clients to connect using both cluster mode enabled and
    cluster mode disabled. After you migrate all Valkey or Redis OSS clients to use cluster mode enabled, you can then
    complete cluster mode configuration and set the cluster mode to Enabled."""

    ENABLED = "enabled"
    DISABLED = "disabled"
    COMPATIBLE = "compatible"

    __str__ = str.__str__


ClusterModeOrStr: TypeAlias = Annotated[ClusterMode | str, open_enum_validator(ClusterMode)]
