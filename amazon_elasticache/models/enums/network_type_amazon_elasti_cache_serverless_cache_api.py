from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkTypeAmazonElastiCacheServerlessCacheApi(str, Enum):
    """The IP protocol version used by the serverless cache. Must be either ipv4 | ipv6 | dual_stack. ipv6 is only
    supported with IPv6-only subnets. If not specified, defaults to ipv4, unless all provided subnets are IPv6-only, in
    which case it defaults to ipv6."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"
    DUAL_STACK = "dual_stack"

    __str__ = str.__str__


NetworkTypeAmazonElastiCacheServerlessCacheApiOrStr: TypeAlias = Annotated[
    NetworkTypeAmazonElastiCacheServerlessCacheApi | str,
    open_enum_validator(NetworkTypeAmazonElastiCacheServerlessCacheApi),
]
