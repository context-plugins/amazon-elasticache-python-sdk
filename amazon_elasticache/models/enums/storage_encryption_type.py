from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageEncryptionType(str, Enum):
    """Indicates the type of encryption for data stored at rest in the replication group. The value is none if at-rest
    encryption is not enabled, sse-elasticache if an ElastiCache service-managed key is used, or sse-kms if a
    customer-managed KMS key is used."""

    NONE = "none"
    SSE_ELASTICACHE = "sse-elasticache"
    SSE_KMS = "sse-kms"

    __str__ = str.__str__


StorageEncryptionTypeOrStr: TypeAlias = Annotated[
    StorageEncryptionType | str, open_enum_validator(StorageEncryptionType)
]
