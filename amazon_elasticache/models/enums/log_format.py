from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogFormat(str, Enum):
    """Returns the log format, either JSON or TEXT"""

    TEXT = "text"
    JSON = "json"

    __str__ = str.__str__


LogFormatOrStr: TypeAlias = Annotated[LogFormat | str, open_enum_validator(LogFormat)]
