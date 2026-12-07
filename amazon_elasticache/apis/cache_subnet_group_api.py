from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    unwrap,
)
from ..errors.create_cache_subnet_group_error import (
    CreateCacheSubnetGroupErrorBody,
    create_cache_subnet_group_error_mapper,
)
from ..errors.delete_cache_subnet_group_error import (
    DeleteCacheSubnetGroupErrorBody,
    delete_cache_subnet_group_error_mapper,
)
from ..errors.describe_cache_subnet_groups_error import (
    DescribeCacheSubnetGroupsErrorBody,
    describe_cache_subnet_groups_error_mapper,
)
from ..errors.modify_cache_subnet_group_error import (
    ModifyCacheSubnetGroupErrorBody,
    modify_cache_subnet_group_error_mapper,
)
from ..models.action_create_cache_subnet_group_request import (
    ActionCreateCacheSubnetGroupRequest,
    ActionCreateCacheSubnetGroupRequestDict,
)
from ..models.action_delete_cache_subnet_group_request import (
    ActionDeleteCacheSubnetGroupRequest,
    ActionDeleteCacheSubnetGroupRequestDict,
)
from ..models.action_describe_cache_subnet_groups_request import (
    ActionDescribeCacheSubnetGroupsRequest,
    ActionDescribeCacheSubnetGroupsRequestDict,
)
from ..models.action_modify_cache_subnet_group_request import (
    ActionModifyCacheSubnetGroupRequest,
    ActionModifyCacheSubnetGroupRequestDict,
)
from ..server.server import Server


class CacheSubnetGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CacheSubnetGroupApiWithRawResponse(client, server, auth)

    def create_cache_subnet_group(
        self,
        body: ActionCreateCacheSubnetGroupRequest | ActionCreateCacheSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new cache subnet group. Use this parameter only when you are creating a cluster in an Amazon
        Virtual Private Cloud (Amazon VPC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSubnetGroupAlreadyExistsFault; CacheSubnetGroupQuotaExceededFault;
                CacheSubnetQuotaExceededFault; InvalidSubnet; SubnetNotAllowedFault; TagQuotaPerResourceExceeded
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_cache_subnet_group(body, request_options=request_options))

    def delete_cache_subnet_group(
        self,
        body: ActionDeleteCacheSubnetGroupRequest | ActionDeleteCacheSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cache subnet group. You cannot delete a default cache subnet group or one that is associated with
        any clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSubnetGroupInUse; CacheSubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_cache_subnet_group(body, request_options=request_options))

    def describe_cache_subnet_groups(
        self,
        body: ActionDescribeCacheSubnetGroupsRequest | ActionDescribeCacheSubnetGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of cache subnet group descriptions. If a subnet group name is specified, the list contains
        only the description of that group. This is applicable only when you have ElastiCache in VPC setup. All
        ElastiCache clusters now launch in VPC by default.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_cache_subnet_groups(body, request_options=request_options))

    def modify_cache_subnet_group(
        self,
        body: ActionModifyCacheSubnetGroupRequest | ActionModifyCacheSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing cache subnet group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSubnetGroupNotFoundFault; CacheSubnetQuotaExceededFault; InvalidSubnet; SubnetInUse;
                SubnetNotAllowedFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_cache_subnet_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> CacheSubnetGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncCacheSubnetGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCacheSubnetGroupApiWithRawResponse(client, server, auth)

    async def create_cache_subnet_group(
        self,
        body: ActionCreateCacheSubnetGroupRequest | ActionCreateCacheSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new cache subnet group. Use this parameter only when you are creating a cluster in an Amazon
        Virtual Private Cloud (Amazon VPC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSubnetGroupAlreadyExistsFault; CacheSubnetGroupQuotaExceededFault;
                CacheSubnetQuotaExceededFault; InvalidSubnet; SubnetNotAllowedFault; TagQuotaPerResourceExceeded
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_cache_subnet_group(body, request_options=request_options))

    async def delete_cache_subnet_group(
        self,
        body: ActionDeleteCacheSubnetGroupRequest | ActionDeleteCacheSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cache subnet group. You cannot delete a default cache subnet group or one that is associated with
        any clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSubnetGroupInUse; CacheSubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_cache_subnet_group(body, request_options=request_options))

    async def describe_cache_subnet_groups(
        self,
        body: ActionDescribeCacheSubnetGroupsRequest | ActionDescribeCacheSubnetGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of cache subnet group descriptions. If a subnet group name is specified, the list contains
        only the description of that group. This is applicable only when you have ElastiCache in VPC setup. All
        ElastiCache clusters now launch in VPC by default.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_cache_subnet_groups(body, request_options=request_options))

    async def modify_cache_subnet_group(
        self,
        body: ActionModifyCacheSubnetGroupRequest | ActionModifyCacheSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing cache subnet group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSubnetGroupNotFoundFault; CacheSubnetQuotaExceededFault; InvalidSubnet; SubnetInUse;
                SubnetNotAllowedFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_cache_subnet_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCacheSubnetGroupApiWithRawResponse:
        return self._with_raw_response


class CacheSubnetGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cache_subnet_group(
        self,
        body: ActionCreateCacheSubnetGroupRequest | ActionCreateCacheSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCacheSubnetGroupErrorBody]:
        """Creates a new cache subnet group. Use this parameter only when you are creating a cluster in an Amazon
        Virtual Private Cloud (Amazon VPC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCacheSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCacheSubnetGroupRequest | ActionCreateCacheSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_cache_subnet_group_error_mapper,
            request_options=request_options,
        )

    def delete_cache_subnet_group(
        self,
        body: ActionDeleteCacheSubnetGroupRequest | ActionDeleteCacheSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCacheSubnetGroupErrorBody]:
        """Deletes a cache subnet group. You cannot delete a default cache subnet group or one that is associated with
        any clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCacheSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteCacheSubnetGroupRequest | ActionDeleteCacheSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_cache_subnet_group_error_mapper,
            request_options=request_options,
        )

    def describe_cache_subnet_groups(
        self,
        body: ActionDescribeCacheSubnetGroupsRequest | ActionDescribeCacheSubnetGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCacheSubnetGroupsErrorBody]:
        """Returns a list of cache subnet group descriptions. If a subnet group name is specified, the list contains
        only the description of that group. This is applicable only when you have ElastiCache in VPC setup. All
        ElastiCache clusters now launch in VPC by default.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCacheSubnetGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCacheSubnetGroupsRequest | ActionDescribeCacheSubnetGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_cache_subnet_groups_error_mapper,
            request_options=request_options,
        )

    def modify_cache_subnet_group(
        self,
        body: ActionModifyCacheSubnetGroupRequest | ActionModifyCacheSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyCacheSubnetGroupErrorBody]:
        """Modifies an existing cache subnet group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyCacheSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyCacheSubnetGroupRequest | ActionModifyCacheSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_cache_subnet_group_error_mapper,
            request_options=request_options,
        )


class AsyncCacheSubnetGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cache_subnet_group(
        self,
        body: ActionCreateCacheSubnetGroupRequest | ActionCreateCacheSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCacheSubnetGroupErrorBody]:
        """Creates a new cache subnet group. Use this parameter only when you are creating a cluster in an Amazon
        Virtual Private Cloud (Amazon VPC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCacheSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCacheSubnetGroupRequest | ActionCreateCacheSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_cache_subnet_group_error_mapper,
            request_options=request_options,
        )

    async def delete_cache_subnet_group(
        self,
        body: ActionDeleteCacheSubnetGroupRequest | ActionDeleteCacheSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCacheSubnetGroupErrorBody]:
        """Deletes a cache subnet group. You cannot delete a default cache subnet group or one that is associated with
        any clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCacheSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteCacheSubnetGroupRequest | ActionDeleteCacheSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_cache_subnet_group_error_mapper,
            request_options=request_options,
        )

    async def describe_cache_subnet_groups(
        self,
        body: ActionDescribeCacheSubnetGroupsRequest | ActionDescribeCacheSubnetGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCacheSubnetGroupsErrorBody]:
        """Returns a list of cache subnet group descriptions. If a subnet group name is specified, the list contains
        only the description of that group. This is applicable only when you have ElastiCache in VPC setup. All
        ElastiCache clusters now launch in VPC by default.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCacheSubnetGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCacheSubnetGroupsRequest | ActionDescribeCacheSubnetGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_cache_subnet_groups_error_mapper,
            request_options=request_options,
        )

    async def modify_cache_subnet_group(
        self,
        body: ActionModifyCacheSubnetGroupRequest | ActionModifyCacheSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyCacheSubnetGroupErrorBody]:
        """Modifies an existing cache subnet group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyCacheSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyCacheSubnetGroupRequest | ActionModifyCacheSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_cache_subnet_group_error_mapper,
            request_options=request_options,
        )
