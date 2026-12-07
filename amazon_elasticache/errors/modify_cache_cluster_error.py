from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyCacheClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyCacheClusterError:
    def map(self, status_code: int, content: bytes) -> ModifyCacheClusterErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_cache_cluster_error_mapper: Final[ErrorMapper[ModifyCacheClusterErrorBody]] = _ModifyCacheClusterError()
