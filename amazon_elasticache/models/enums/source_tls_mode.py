from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceTlsMode(str, Enum):
    """The TLS mode to use when connecting to the source. Valid values are none and verify-ca."""

    NONE = "none"
    VERIFY_CA = "verify-ca"

    __str__ = str.__str__


SourceTlsModeOrStr: TypeAlias = Annotated[SourceTlsMode | str, open_enum_validator(SourceTlsMode)]
