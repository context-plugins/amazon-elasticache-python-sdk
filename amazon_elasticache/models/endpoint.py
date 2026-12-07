from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Endpoint(SdkBaseModel):
    address: Optional[str] = Field(default=UNSET, alias="Address")
    """The DNS hostname of the cache node."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number that the cache engine is listening on."""


class EndpointDict(TypedDict):
    address: NotRequired[str]
    port: NotRequired[int]
