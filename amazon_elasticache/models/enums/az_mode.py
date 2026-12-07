from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AzMode(str, Enum):
    """Specifies whether the nodes in this Memcached cluster are created in a single Availability Zone or created across
    multiple Availability Zones in the cluster's region. This parameter is only supported for Memcached clusters. If the
    AZMode and PreferredAvailabilityZones are not specified, ElastiCache assumes single-az mode."""

    SINGLE_AZ = "single-az"
    CROSS_AZ = "cross-az"

    __str__ = str.__str__


AzModeOrStr: TypeAlias = Annotated[AzMode | str, open_enum_validator(AzMode)]
