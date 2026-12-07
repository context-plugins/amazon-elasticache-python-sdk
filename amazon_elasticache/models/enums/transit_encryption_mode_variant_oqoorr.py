from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransitEncryptionModeVariantOqoorr(str, Enum):
    """A setting that allows you to migrate your clients to use in-transit encryption, with no downtime. When setting
    TransitEncryptionEnabled to true, you can set your TransitEncryptionMode to preferred in the same request, to allow
    both encrypted and unencrypted connections at the same time. Once you migrate all your Valkey or Redis OSS clients
    to use encrypted connections you can modify the value to required to allow encrypted connections only. Setting
    TransitEncryptionMode to required is a two-step process that requires you to first set the TransitEncryptionMode to
    preferred, after that you can s"""

    PREFERRED = "preferred"
    REQUIRED = "required"

    __str__ = str.__str__


TransitEncryptionModeVariantOqoorrOrStr: TypeAlias = Annotated[
    TransitEncryptionModeVariantOqoorr | str, open_enum_validator(TransitEncryptionModeVariantOqoorr)
]
