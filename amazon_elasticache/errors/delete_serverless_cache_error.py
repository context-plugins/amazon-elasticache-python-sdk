from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteServerlessCacheErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteServerlessCacheError:
    def map(self, status_code: int, content: bytes) -> DeleteServerlessCacheErrorBody:
        match status_code:
            case 400 | 404 | 408:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_serverless_cache_error_mapper: Final[ErrorMapper[DeleteServerlessCacheErrorBody]] = _DeleteServerlessCacheError()
