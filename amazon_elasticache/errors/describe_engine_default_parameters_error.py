from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEngineDefaultParametersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEngineDefaultParametersError:
    def map(self, status_code: int, content: bytes) -> DescribeEngineDefaultParametersErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_engine_default_parameters_error_mapper: Final[
    ErrorMapper[DescribeEngineDefaultParametersErrorBody]
] = _DescribeEngineDefaultParametersError()
