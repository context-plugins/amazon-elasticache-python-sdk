from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompleteMigrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompleteMigrationError:
    def map(self, status_code: int, content: bytes) -> CompleteMigrationErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


complete_migration_error_mapper: Final[ErrorMapper[CompleteMigrationErrorBody]] = _CompleteMigrationError()
