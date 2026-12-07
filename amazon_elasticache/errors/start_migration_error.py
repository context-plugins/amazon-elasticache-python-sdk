from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartMigrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartMigrationError:
    def map(self, status_code: int, content: bytes) -> StartMigrationErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_migration_error_mapper: Final[ErrorMapper[StartMigrationErrorBody]] = _StartMigrationError()
