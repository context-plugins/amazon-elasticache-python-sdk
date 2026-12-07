from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomerNodeEndpoint(SdkBaseModel):
    address: Optional[str] = Field(default=UNSET, alias="Address")
    """The address of the node endpoint"""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port of the node endpoint"""


class CustomerNodeEndpointDict(TypedDict):
    address: NotRequired[str]
    port: NotRequired[int]
