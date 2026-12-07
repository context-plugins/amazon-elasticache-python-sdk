from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateGlobalReplicationGroupRequest(SdkBaseModel):
    action: Literal["CreateGlobalReplicationGroup"] = Field(default="CreateGlobalReplicationGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    global_replication_group_id_suffix: str = Field(alias="GlobalReplicationGroupIdSuffix")
    """The suffix name of a Global datastore. Amazon ElastiCache automatically applies a prefix to the Global datastore
    ID when it is created. Each Amazon Region has its own prefix. For instance, a Global datastore ID created in the
    US-West-1 region will begin with "dsdfu" along with the suffix name you provide. The suffix, combined with the
    auto-generated prefix, guarantees uniqueness of the Global datastore name across multiple regions. For a full list
    of Amazon Regions and their respective Global datastore iD prefixes, see Using the Amazon CLI with Global datastores
    ."""

    global_replication_group_description: Optional[str] = Field(
        default=UNSET, alias="GlobalReplicationGroupDescription"
    )
    """Provides details of the Global datastore"""

    primary_replication_group_id: str = Field(alias="PrimaryReplicationGroupId")
    """The name of the primary cluster that accepts writes and will replicate updates to the secondary cluster. This
    value is stored as a lowercase string."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag
    value, although null is accepted."""


class ActionCreateGlobalReplicationGroupRequestDict(TypedDict):
    action: Literal["CreateGlobalReplicationGroup"]
    version: Literal["2015-02-02"]
    global_replication_group_id_suffix: str
    global_replication_group_description: NotRequired[str]
    primary_replication_group_id: str
    tags: NotRequired[list[TagModelDict]]
