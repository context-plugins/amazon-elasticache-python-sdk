from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeServerlessCachesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeServerlessCachesError:
    def map(self, status_code: int, content: bytes) -> DescribeServerlessCachesErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_serverless_caches_error_mapper: Final[
    ErrorMapper[DescribeServerlessCachesErrorBody]
] = _DescribeServerlessCachesError()
