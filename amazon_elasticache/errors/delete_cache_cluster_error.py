from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteCacheClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteCacheClusterError:
    def map(self, status_code: int, content: bytes) -> DeleteCacheClusterErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_cache_cluster_error_mapper: Final[ErrorMapper[DeleteCacheClusterErrorBody]] = _DeleteCacheClusterError()
