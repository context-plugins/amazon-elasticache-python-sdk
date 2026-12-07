from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageEncryptionTypeServerlessCache(str, Enum):
    """Indicates the type of encryption for data stored at rest in the serverless cache. Serverless caches are always
    encrypted at rest. The value is sse-elasticache if an ElastiCache service-managed key is used, or sse-kms if a
    customer-managed KMS key is used."""

    NONE = "none"
    SSE_ELASTICACHE = "sse-elasticache"
    SSE_KMS = "sse-kms"

    __str__ = str.__str__


StorageEncryptionTypeServerlessCacheOrStr: TypeAlias = Annotated[
    StorageEncryptionTypeServerlessCache | str, open_enum_validator(StorageEncryptionTypeServerlessCache)
]
