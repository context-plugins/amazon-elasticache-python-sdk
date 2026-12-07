from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyCacheSubnetGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyCacheSubnetGroupError:
    def map(self, status_code: int, content: bytes) -> ModifyCacheSubnetGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_cache_subnet_group_error_mapper: Final[
    ErrorMapper[ModifyCacheSubnetGroupErrorBody]
] = _ModifyCacheSubnetGroupError()
