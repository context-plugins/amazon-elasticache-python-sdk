from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteCacheSubnetGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteCacheSubnetGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteCacheSubnetGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_cache_subnet_group_error_mapper: Final[
    ErrorMapper[DeleteCacheSubnetGroupErrorBody]
] = _DeleteCacheSubnetGroupError()
