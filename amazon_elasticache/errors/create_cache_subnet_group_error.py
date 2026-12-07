from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateCacheSubnetGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateCacheSubnetGroupError:
    def map(self, status_code: int, content: bytes) -> CreateCacheSubnetGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_cache_subnet_group_error_mapper: Final[
    ErrorMapper[CreateCacheSubnetGroupErrorBody]
] = _CreateCacheSubnetGroupError()
