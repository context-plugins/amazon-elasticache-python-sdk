from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeCacheSubnetGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeCacheSubnetGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeCacheSubnetGroupsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_cache_subnet_groups_error_mapper: Final[
    ErrorMapper[DescribeCacheSubnetGroupsErrorBody]
] = _DescribeCacheSubnetGroupsError()
