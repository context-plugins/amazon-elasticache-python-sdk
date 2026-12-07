from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyUserGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyUserGroupError:
    def map(self, status_code: int, content: bytes) -> ModifyUserGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_user_group_error_mapper: Final[ErrorMapper[ModifyUserGroupErrorBody]] = _ModifyUserGroupError()
