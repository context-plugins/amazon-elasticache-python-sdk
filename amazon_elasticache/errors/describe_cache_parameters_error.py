from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeCacheParametersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeCacheParametersError:
    def map(self, status_code: int, content: bytes) -> DescribeCacheParametersErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_cache_parameters_error_mapper: Final[
    ErrorMapper[DescribeCacheParametersErrorBody]
] = _DescribeCacheParametersError()
