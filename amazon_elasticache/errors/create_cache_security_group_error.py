from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateCacheSecurityGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateCacheSecurityGroupError:
    def map(self, status_code: int, content: bytes) -> CreateCacheSecurityGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_cache_security_group_error_mapper: Final[
    ErrorMapper[CreateCacheSecurityGroupErrorBody]
] = _CreateCacheSecurityGroupError()
