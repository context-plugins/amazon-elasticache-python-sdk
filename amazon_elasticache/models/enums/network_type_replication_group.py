from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkTypeReplicationGroup(str, Enum):
    """Must be either ipv4 | ipv6 | dual_stack. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS
    engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all instances built on the Nitro system."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"
    DUAL_STACK = "dual_stack"

    __str__ = str.__str__


NetworkTypeReplicationGroupOrStr: TypeAlias = Annotated[
    NetworkTypeReplicationGroup | str, open_enum_validator(NetworkTypeReplicationGroup)
]
