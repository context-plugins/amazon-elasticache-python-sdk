from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateUserGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateUserGroupError:
    def map(self, status_code: int, content: bytes) -> CreateUserGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_user_group_error_mapper: Final[ErrorMapper[CreateUserGroupErrorBody]] = _CreateUserGroupError()
