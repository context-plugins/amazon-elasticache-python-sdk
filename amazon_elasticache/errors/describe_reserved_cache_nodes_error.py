from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReservedCacheNodesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReservedCacheNodesError:
    def map(self, status_code: int, content: bytes) -> DescribeReservedCacheNodesErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_reserved_cache_nodes_error_mapper: Final[
    ErrorMapper[DescribeReservedCacheNodesErrorBody]
] = _DescribeReservedCacheNodesError()
