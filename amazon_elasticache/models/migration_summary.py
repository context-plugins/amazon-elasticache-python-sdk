from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint import Endpoint, EndpointDict


class MigrationSummary(SdkBaseModel):
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The current status of the migration."""

    migration_endpoint: Optional[Endpoint] = Field(default=UNSET, alias="MigrationEndpoint")
    cutover_mode: Optional[str] = Field(default=UNSET, alias="CutoverMode")
    """The cutover configuration for the migration."""


class MigrationSummaryDict(TypedDict):
    status: NotRequired[str]
    migration_endpoint: NotRequired[EndpointDict]
    cutover_mode: NotRequired[str]
