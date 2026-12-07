from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RevokeCacheSecurityGroupIngressErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RevokeCacheSecurityGroupIngressError:
    def map(self, status_code: int, content: bytes) -> RevokeCacheSecurityGroupIngressErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


revoke_cache_security_group_ingress_error_mapper: Final[
    ErrorMapper[RevokeCacheSecurityGroupIngressErrorBody]
] = _RevokeCacheSecurityGroupIngressError()
