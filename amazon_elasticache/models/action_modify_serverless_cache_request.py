from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_usage_limits import CacheUsageLimits, CacheUsageLimitsDict


class ActionModifyServerlessCacheRequest(SdkBaseModel):
    action: Literal["ModifyServerlessCache"] = Field(default="ModifyServerlessCache", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    serverless_cache_name: str = Field(alias="ServerlessCacheName")
    """User-provided identifier for the serverless cache to be modified."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """User provided description for the serverless cache. Default = NULL, i.e. the existing description is not
    removed/modified. The description has a maximum length of 255 characters."""

    cache_usage_limits: Optional[CacheUsageLimits] = Field(default=UNSET, alias="CacheUsageLimits")
    remove_user_group: Optional[bool] = Field(default=UNSET, alias="RemoveUserGroup")
    """The identifier of the UserGroup to be removed from association with the Valkey and Redis OSS serverless cache.
    Available for Valkey and Redis OSS only. Default is NULL."""

    user_group_id: Optional[str] = Field(default=UNSET, alias="UserGroupId")
    """The identifier of the UserGroup to be associated with the serverless cache. Available for Valkey and Redis OSS
    only. Default is NULL - the existing UserGroup is not removed."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The new list of VPC security groups to be associated with the serverless cache. Populating this list means the
    current VPC security groups will be removed. This security group is used to authorize traffic access for the VPC
    end-point (private-link). Default = NULL - the existing list of VPC security groups is not removed."""

    snapshot_retention_limit: Optional[int] = Field(default=UNSET, alias="SnapshotRetentionLimit")
    """The number of days for which Elasticache retains automatic snapshots before deleting them. Available for Valkey,
    Redis OSS and Serverless Memcached only. Default = NULL, i.e. the existing snapshot-retention-limit will not be
    removed or modified. The maximum value allowed is 35 days."""

    daily_snapshot_time: Optional[str] = Field(default=UNSET, alias="DailySnapshotTime")
    """The daily time during which Elasticache begins taking a daily snapshot of the serverless cache. Available for
    Valkey, Redis OSS and Serverless Memcached only. The default is NULL, i.e. the existing snapshot time configured for
    the cluster is not removed."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """Modifies the engine listed in a serverless cache request. The options are valkey, memcached or redis."""

    major_engine_version: Optional[str] = Field(default=UNSET, alias="MajorEngineVersion")
    """Modifies the engine vesion listed in a serverless cache request."""


class ActionModifyServerlessCacheRequestDict(TypedDict):
    action: Literal["ModifyServerlessCache"]
    version: Literal["2015-02-02"]
    serverless_cache_name: str
    description: NotRequired[str]
    cache_usage_limits: NotRequired[CacheUsageLimitsDict]
    remove_user_group: NotRequired[bool]
    user_group_id: NotRequired[str]
    security_group_ids: NotRequired[list[str]]
    snapshot_retention_limit: NotRequired[int]
    daily_snapshot_time: NotRequired[str]
    engine: NotRequired[str]
    major_engine_version: NotRequired[str]
