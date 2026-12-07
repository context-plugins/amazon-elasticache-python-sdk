from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResetCacheParameterGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResetCacheParameterGroupError:
    def map(self, status_code: int, content: bytes) -> ResetCacheParameterGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reset_cache_parameter_group_error_mapper: Final[
    ErrorMapper[ResetCacheParameterGroupErrorBody]
] = _ResetCacheParameterGroupError()
