from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PrepareMigrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PrepareMigrationError:
    def map(self, status_code: int, content: bytes) -> PrepareMigrationErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


prepare_migration_error_mapper: Final[ErrorMapper[PrepareMigrationErrorBody]] = _PrepareMigrationError()
