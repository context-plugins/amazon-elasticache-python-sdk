from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.amazon_elasticache_api import AmazonElasticacheApi
from .apis.cache_parameter_group_api import CacheParameterGroupApi
from .apis.cache_security_group_api import CacheSecurityGroupApi
from .apis.cache_subnet_group_api import CacheSubnetGroupApi
from .apis.global_replication_group_api import GlobalReplicationGroupApi
from .apis.migration import Migration
from .apis.operations import Operations
from .apis.serverless_cache_api import ServerlessCacheApi
from .apis.serverless_cache_snapshot_api import ServerlessCacheSnapshotApi
from .apis.snapshot_api import SnapshotApi
from .apis.tag_api import TagApi
from .apis.update_action_api import UpdateActionApi
from .apis.user_api import UserApi
from .apis.user_group_api import UserGroupApi
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonElasticacheClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonElasticacheClient(BaseAmazonElasticacheClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonElasticacheClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_ELASTICACHE_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def amazon_elasticache_api(self) -> AmazonElasticacheApi:
        return AmazonElasticacheApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cache_parameter_group_api(self) -> CacheParameterGroupApi:
        return CacheParameterGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cache_security_group_api(self) -> CacheSecurityGroupApi:
        return CacheSecurityGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cache_subnet_group_api(self) -> CacheSubnetGroupApi:
        return CacheSubnetGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def global_replication_group_api(self) -> GlobalReplicationGroupApi:
        return GlobalReplicationGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def migration(self) -> Migration:
        return Migration(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def serverless_cache_api(self) -> ServerlessCacheApi:
        return ServerlessCacheApi(self._raw_client, self._server, self._auth)

    @cached_property
    def serverless_cache_snapshot_api(self) -> ServerlessCacheSnapshotApi:
        return ServerlessCacheSnapshotApi(self._raw_client, self._server, self._auth)

    @cached_property
    def snapshot_api(self) -> SnapshotApi:
        return SnapshotApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tag_api(self) -> TagApi:
        return TagApi(self._raw_client, self._server, self._auth)

    @cached_property
    def update_action_api(self) -> UpdateActionApi:
        return UpdateActionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def user_api(self) -> UserApi:
        return UserApi(self._raw_client, self._server, self._auth)

    @cached_property
    def user_group_api(self) -> UserGroupApi:
        return UserGroupApi(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonElasticacheClient
