from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionTypeAmazonElastiCacheServerlessCacheApi(str, Enum):
    """The connection type for the serverless cache. Must be either vpc | public. Use vpc to access the cache through a
    VPC endpoint, or public to access the cache over the internet. If not specified, defaults to vpc. This value cannot
    be changed after the serverless cache is created. Setting this to public requires Valkey 9 or above."""

    VPC = "vpc"
    PUBLIC = "public"

    __str__ = str.__str__


ConnectionTypeAmazonElastiCacheServerlessCacheApiOrStr: TypeAlias = Annotated[
    ConnectionTypeAmazonElastiCacheServerlessCacheApi | str,
    open_enum_validator(ConnectionTypeAmazonElastiCacheServerlessCacheApi),
]
