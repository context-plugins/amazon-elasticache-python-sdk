from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthTokenStatus(str, Enum):
    """The auth token status"""

    SETTING = "SETTING"
    ROTATING = "ROTATING"

    __str__ = str.__str__


AuthTokenStatusOrStr: TypeAlias = Annotated[AuthTokenStatus | str, open_enum_validator(AuthTokenStatus)]
