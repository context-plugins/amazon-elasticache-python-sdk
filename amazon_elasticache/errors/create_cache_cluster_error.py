from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateCacheClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateCacheClusterError:
    def map(self, status_code: int, content: bytes) -> CreateCacheClusterErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_cache_cluster_error_mapper: Final[ErrorMapper[CreateCacheClusterErrorBody]] = _CreateCacheClusterError()
