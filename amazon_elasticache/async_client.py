from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.amazon_elasticache_api import AsyncAmazonElasticacheApi
from .apis.cache_parameter_group_api import AsyncCacheParameterGroupApi
from .apis.cache_security_group_api import AsyncCacheSecurityGroupApi
from .apis.cache_subnet_group_api import AsyncCacheSubnetGroupApi
from .apis.global_replication_group_api import AsyncGlobalReplicationGroupApi
from .apis.migration import AsyncMigration
from .apis.operations import AsyncOperations
from .apis.serverless_cache_api import AsyncServerlessCacheApi
from .apis.serverless_cache_snapshot_api import AsyncServerlessCacheSnapshotApi
from .apis.snapshot_api import AsyncSnapshotApi
from .apis.tag_api import AsyncTagApi
from .apis.update_action_api import AsyncUpdateActionApi
from .apis.user_api import AsyncUserApi
from .apis.user_group_api import AsyncUserGroupApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonElasticacheClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonElasticacheClient(BaseAmazonElasticacheClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def amazon_elasticache_api(self) -> AsyncAmazonElasticacheApi:
        return AsyncAmazonElasticacheApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cache_parameter_group_api(self) -> AsyncCacheParameterGroupApi:
        return AsyncCacheParameterGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cache_security_group_api(self) -> AsyncCacheSecurityGroupApi:
        return AsyncCacheSecurityGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cache_subnet_group_api(self) -> AsyncCacheSubnetGroupApi:
        return AsyncCacheSubnetGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def global_replication_group_api(self) -> AsyncGlobalReplicationGroupApi:
        return AsyncGlobalReplicationGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def migration(self) -> AsyncMigration:
        return AsyncMigration(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def serverless_cache_api(self) -> AsyncServerlessCacheApi:
        return AsyncServerlessCacheApi(self._raw_client, self._server, self._auth)

    @cached_property
    def serverless_cache_snapshot_api(self) -> AsyncServerlessCacheSnapshotApi:
        return AsyncServerlessCacheSnapshotApi(self._raw_client, self._server, self._auth)

    @cached_property
    def snapshot_api(self) -> AsyncSnapshotApi:
        return AsyncSnapshotApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tag_api(self) -> AsyncTagApi:
        return AsyncTagApi(self._raw_client, self._server, self._auth)

    @cached_property
    def update_action_api(self) -> AsyncUpdateActionApi:
        return AsyncUpdateActionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def user_api(self) -> AsyncUserApi:
        return AsyncUserApi(self._raw_client, self._server, self._auth)

    @cached_property
    def user_group_api(self) -> AsyncUserGroupApi:
        return AsyncUserGroupApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonElasticacheClient
