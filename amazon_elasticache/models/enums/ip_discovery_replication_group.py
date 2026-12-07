from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpDiscoveryReplicationGroup(str, Enum):
    """The network type you choose when modifying a cluster, either ipv4 | ipv6. IPv6 is supported for workloads using
    Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all
    instances built on the Nitro system."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


IpDiscoveryReplicationGroupOrStr: TypeAlias = Annotated[
    IpDiscoveryReplicationGroup | str, open_enum_validator(IpDiscoveryReplicationGroup)
]
