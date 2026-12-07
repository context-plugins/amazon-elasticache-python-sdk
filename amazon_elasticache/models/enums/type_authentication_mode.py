from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAuthenticationMode(str, Enum):
    """Specifies the authentication type. Possible options are IAM authentication, password and no password."""

    PASSWORD = "password"
    NO_PASSWORD_REQUIRED = "no-password-required"
    IAM = "iam"

    __str__ = str.__str__


TypeAuthenticationModeOrStr: TypeAlias = Annotated[
    TypeAuthenticationMode | str, open_enum_validator(TypeAuthenticationMode)
]
