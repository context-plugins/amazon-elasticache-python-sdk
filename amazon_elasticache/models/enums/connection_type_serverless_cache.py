from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionTypeServerlessCache(str, Enum):
    """The connection type for the serverless cache. Must be either vpc | public. If not specified, defaults to vpc."""

    VPC = "vpc"
    PUBLIC = "public"

    __str__ = str.__str__


ConnectionTypeServerlessCacheOrStr: TypeAlias = Annotated[
    ConnectionTypeServerlessCache | str, open_enum_validator(ConnectionTypeServerlessCache)
]
