from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutomaticFailoverAmazonElastiCacheGlobalReplicationGroupApi(str, Enum):
    """Indicates whether automatic failover is enabled for the replication group."""

    ENABLED = "enabled"
    DISABLED = "disabled"
    ENABLING = "enabling"
    DISABLING = "disabling"

    __str__ = str.__str__


AutomaticFailoverAmazonElastiCacheGlobalReplicationGroupApiOrStr: TypeAlias = Annotated[
    AutomaticFailoverAmazonElastiCacheGlobalReplicationGroupApi | str,
    open_enum_validator(AutomaticFailoverAmazonElastiCacheGlobalReplicationGroupApi),
]
