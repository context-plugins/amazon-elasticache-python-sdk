from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteCacheSecurityGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteCacheSecurityGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteCacheSecurityGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_cache_security_group_error_mapper: Final[
    ErrorMapper[DeleteCacheSecurityGroupErrorBody]
] = _DeleteCacheSecurityGroupError()
