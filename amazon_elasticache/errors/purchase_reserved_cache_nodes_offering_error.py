from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PurchaseReservedCacheNodesOfferingErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PurchaseReservedCacheNodesOfferingError:
    def map(self, status_code: int, content: bytes) -> PurchaseReservedCacheNodesOfferingErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


purchase_reserved_cache_nodes_offering_error_mapper: Final[
    ErrorMapper[PurchaseReservedCacheNodesOfferingErrorBody]
] = _PurchaseReservedCacheNodesOfferingError()
