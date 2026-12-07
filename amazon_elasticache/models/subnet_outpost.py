from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubnetOutpost(SdkBaseModel):
    subnet_outpost_arn: Optional[str] = Field(default=UNSET, alias="SubnetOutpostArn")
    """The outpost ARN of the subnet."""


class SubnetOutpostDict(TypedDict):
    subnet_outpost_arn: NotRequired[str]
