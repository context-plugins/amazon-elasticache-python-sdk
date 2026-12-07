from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeCacheParameterGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeCacheParameterGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeCacheParameterGroupsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_cache_parameter_groups_error_mapper: Final[
    ErrorMapper[DescribeCacheParameterGroupsErrorBody]
] = _DescribeCacheParameterGroupsError()
