from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransitEncryptionMode(str, Enum):
    """A setting that allows you to migrate your clients to use in-transit encryption, with no downtime."""

    PREFERRED = "preferred"
    REQUIRED = "required"

    __str__ = str.__str__


TransitEncryptionModeOrStr: TypeAlias = Annotated[
    TransitEncryptionMode | str, open_enum_validator(TransitEncryptionMode)
]
