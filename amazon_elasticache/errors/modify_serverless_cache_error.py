from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyServerlessCacheErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyServerlessCacheError:
    def map(self, status_code: int, content: bytes) -> ModifyServerlessCacheErrorBody:
        match status_code:
            case 400 | 404 | 408:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_serverless_cache_error_mapper: Final[ErrorMapper[ModifyServerlessCacheErrorBody]] = _ModifyServerlessCacheError()
