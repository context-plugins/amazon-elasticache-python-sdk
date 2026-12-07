from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """Indicates whether the user requires a password to authenticate."""

    PASSWORD = "password"
    NO_PASSWORD = "no-password"
    IAM = "iam"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
