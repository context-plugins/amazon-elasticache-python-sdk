from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeCacheClustersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeCacheClustersError:
    def map(self, status_code: int, content: bytes) -> DescribeCacheClustersErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_cache_clusters_error_mapper: Final[ErrorMapper[DescribeCacheClustersErrorBody]] = _DescribeCacheClustersError()
