from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AzModeAmazonElastiCacheOperationsApi(str, Enum):
    """Specifies whether the new nodes in this Memcached cluster are all created in a single Availability Zone or
    created across multiple Availability Zones. Valid values: single-az | cross-az. This option is only supported for
    Memcached clusters. You cannot specify single-az if the Memcached cluster already has cache nodes in different
    Availability Zones. If cross-az is specified, existing Memcached nodes remain in their current Availability Zone.
    Only newly created nodes are located in different Availability Zones."""

    SINGLE_AZ = "single-az"
    CROSS_AZ = "cross-az"

    __str__ = str.__str__


AzModeAmazonElastiCacheOperationsApiOrStr: TypeAlias = Annotated[
    AzModeAmazonElastiCacheOperationsApi | str, open_enum_validator(AzModeAmazonElastiCacheOperationsApi)
]
