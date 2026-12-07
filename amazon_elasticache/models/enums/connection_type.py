from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionType(str, Enum):
    """The connection type for the serverless cache. Must be either vpc | public. If not specified, defaults to vpc."""

    VPC = "vpc"
    PUBLIC = "public"

    __str__ = str.__str__


ConnectionTypeOrStr: TypeAlias = Annotated[ConnectionType | str, open_enum_validator(ConnectionType)]
