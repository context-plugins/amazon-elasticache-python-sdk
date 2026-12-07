from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReservedCacheNodesOfferingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReservedCacheNodesOfferingsError:
    def map(self, status_code: int, content: bytes) -> DescribeReservedCacheNodesOfferingsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_reserved_cache_nodes_offerings_error_mapper: Final[
    ErrorMapper[DescribeReservedCacheNodesOfferingsErrorBody]
] = _DescribeReservedCacheNodesOfferingsError()
