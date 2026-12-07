from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceType(str, Enum):
    """The event source to retrieve events for. If no value is specified, all events are returned."""

    CACHE_CLUSTER = "cache-cluster"
    CACHE_PARAMETER_GROUP = "cache-parameter-group"
    CACHE_SECURITY_GROUP = "cache-security-group"
    CACHE_SUBNET_GROUP = "cache-subnet-group"
    REPLICATION_GROUP = "replication-group"
    SERVERLESS_CACHE = "serverless-cache"
    SERVERLESS_CACHE_SNAPSHOT = "serverless-cache-snapshot"
    USER = "user"
    USER_GROUP = "user-group"

    __str__ = str.__str__


SourceTypeOrStr: TypeAlias = Annotated[SourceType | str, open_enum_validator(SourceType)]
