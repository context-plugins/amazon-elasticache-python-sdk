from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AuthorizeCacheSecurityGroupIngressErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AuthorizeCacheSecurityGroupIngressError:
    def map(self, status_code: int, content: bytes) -> AuthorizeCacheSecurityGroupIngressErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


authorize_cache_security_group_ingress_error_mapper: Final[
    ErrorMapper[AuthorizeCacheSecurityGroupIngressErrorBody]
] = _AuthorizeCacheSecurityGroupIngressError()
