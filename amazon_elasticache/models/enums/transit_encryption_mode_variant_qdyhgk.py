from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransitEncryptionModeVariantQdyhgk(str, Enum):
    """A setting that allows you to migrate your clients to use in-transit encryption, with no downtime. You must set
    TransitEncryptionEnabled to true, for your existing cluster, and set TransitEncryptionMode to preferred in the same
    request to allow both encrypted and unencrypted connections at the same time. Once you migrate all your Valkey or
    Redis OSS clients to use encrypted connections you can set the value to required to allow encrypted connections
    only. Setting TransitEncryptionMode to required is a two-step process that requires you to first set the
    TransitEncryptionMode to preferred, after"""

    PREFERRED = "preferred"
    REQUIRED = "required"

    __str__ = str.__str__


TransitEncryptionModeVariantQdyhgkOrStr: TypeAlias = Annotated[
    TransitEncryptionModeVariantQdyhgk | str, open_enum_validator(TransitEncryptionModeVariantQdyhgk)
]
