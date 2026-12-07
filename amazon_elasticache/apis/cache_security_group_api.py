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
from ..errors.create_cache_security_group_error import (
    CreateCacheSecurityGroupErrorBody,
    create_cache_security_group_error_mapper,
)
from ..errors.delete_cache_security_group_error import (
    DeleteCacheSecurityGroupErrorBody,
    delete_cache_security_group_error_mapper,
)
from ..errors.describe_cache_security_groups_error import (
    DescribeCacheSecurityGroupsErrorBody,
    describe_cache_security_groups_error_mapper,
)
from ..models.action_create_cache_security_group_request import (
    ActionCreateCacheSecurityGroupRequest,
    ActionCreateCacheSecurityGroupRequestDict,
)
from ..models.action_delete_cache_security_group_request import (
    ActionDeleteCacheSecurityGroupRequest,
    ActionDeleteCacheSecurityGroupRequestDict,
)
from ..models.action_describe_cache_security_groups_request import (
    ActionDescribeCacheSecurityGroupsRequest,
    ActionDescribeCacheSecurityGroupsRequestDict,
)
from ..server.server import Server


class CacheSecurityGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CacheSecurityGroupApiWithRawResponse(client, server, auth)

    def create_cache_security_group(
        self,
        body: ActionCreateCacheSecurityGroupRequest | ActionCreateCacheSecurityGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new cache security group. Use a cache security group to control access to one or more clusters.
        Cache security groups are only used when you are creating a cluster outside of an Amazon Virtual Private Cloud
        (Amazon VPC). If you are creating a cluster inside of a VPC, use a cache subnet group instead. For more
        information, see CreateCacheSubnetGroup.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSecurityGroupAlreadyExistsFault; CacheSecurityGroupQuotaExceededFault;
                InvalidParameterCombinationException; InvalidParameterValueException; TagQuotaPerResourceExceeded
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_cache_security_group(body, request_options=request_options))

    def delete_cache_security_group(
        self,
        body: ActionDeleteCacheSecurityGroupRequest | ActionDeleteCacheSecurityGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cache security group. You cannot delete a cache security group if it is associated with any
        clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSecurityGroupNotFoundFault InvalidCacheSecurityGroupStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_cache_security_group(body, request_options=request_options))

    def describe_cache_security_groups(
        self,
        body: ActionDescribeCacheSecurityGroupsRequest | ActionDescribeCacheSecurityGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of cache security group descriptions. If a cache security group name is specified, the list
        contains only the description of that group. This applicable only when you have ElastiCache in Classic setup

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSecurityGroupNotFoundFault InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_cache_security_groups(body, request_options=request_options))

    @property
    def with_raw_response(self) -> CacheSecurityGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncCacheSecurityGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCacheSecurityGroupApiWithRawResponse(client, server, auth)

    async def create_cache_security_group(
        self,
        body: ActionCreateCacheSecurityGroupRequest | ActionCreateCacheSecurityGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new cache security group. Use a cache security group to control access to one or more clusters.
        Cache security groups are only used when you are creating a cluster outside of an Amazon Virtual Private Cloud
        (Amazon VPC). If you are creating a cluster inside of a VPC, use a cache subnet group instead. For more
        information, see CreateCacheSubnetGroup.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSecurityGroupAlreadyExistsFault; CacheSecurityGroupQuotaExceededFault;
                InvalidParameterCombinationException; InvalidParameterValueException; TagQuotaPerResourceExceeded
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_cache_security_group(body, request_options=request_options))

    async def delete_cache_security_group(
        self,
        body: ActionDeleteCacheSecurityGroupRequest | ActionDeleteCacheSecurityGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cache security group. You cannot delete a cache security group if it is associated with any
        clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSecurityGroupNotFoundFault InvalidCacheSecurityGroupStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_cache_security_group(body, request_options=request_options))

    async def describe_cache_security_groups(
        self,
        body: ActionDescribeCacheSecurityGroupsRequest | ActionDescribeCacheSecurityGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of cache security group descriptions. If a cache security group name is specified, the list
        contains only the description of that group. This applicable only when you have ElastiCache in Classic setup

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheSecurityGroupNotFoundFault InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_cache_security_groups(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCacheSecurityGroupApiWithRawResponse:
        return self._with_raw_response


class CacheSecurityGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cache_security_group(
        self,
        body: ActionCreateCacheSecurityGroupRequest | ActionCreateCacheSecurityGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCacheSecurityGroupErrorBody]:
        """Creates a new cache security group. Use a cache security group to control access to one or more clusters.
        Cache security groups are only used when you are creating a cluster outside of an Amazon Virtual Private Cloud
        (Amazon VPC). If you are creating a cluster inside of a VPC, use a cache subnet group instead. For more
        information, see CreateCacheSubnetGroup.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCacheSecurityGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCacheSecurityGroupRequest | ActionCreateCacheSecurityGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_cache_security_group_error_mapper,
            request_options=request_options,
        )

    def delete_cache_security_group(
        self,
        body: ActionDeleteCacheSecurityGroupRequest | ActionDeleteCacheSecurityGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCacheSecurityGroupErrorBody]:
        """Deletes a cache security group. You cannot delete a cache security group if it is associated with any
        clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCacheSecurityGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteCacheSecurityGroupRequest | ActionDeleteCacheSecurityGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_cache_security_group_error_mapper,
            request_options=request_options,
        )

    def describe_cache_security_groups(
        self,
        body: ActionDescribeCacheSecurityGroupsRequest | ActionDescribeCacheSecurityGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCacheSecurityGroupsErrorBody]:
        """Returns a list of cache security group descriptions. If a cache security group name is specified, the list
        contains only the description of that group. This applicable only when you have ElastiCache in Classic setup

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCacheSecurityGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCacheSecurityGroupsRequest | ActionDescribeCacheSecurityGroupsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_cache_security_groups_error_mapper,
            request_options=request_options,
        )


class AsyncCacheSecurityGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cache_security_group(
        self,
        body: ActionCreateCacheSecurityGroupRequest | ActionCreateCacheSecurityGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCacheSecurityGroupErrorBody]:
        """Creates a new cache security group. Use a cache security group to control access to one or more clusters.
        Cache security groups are only used when you are creating a cluster outside of an Amazon Virtual Private Cloud
        (Amazon VPC). If you are creating a cluster inside of a VPC, use a cache subnet group instead. For more
        information, see CreateCacheSubnetGroup.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCacheSecurityGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCacheSecurityGroupRequest | ActionCreateCacheSecurityGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_cache_security_group_error_mapper,
            request_options=request_options,
        )

    async def delete_cache_security_group(
        self,
        body: ActionDeleteCacheSecurityGroupRequest | ActionDeleteCacheSecurityGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCacheSecurityGroupErrorBody]:
        """Deletes a cache security group. You cannot delete a cache security group if it is associated with any
        clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCacheSecurityGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteCacheSecurityGroupRequest | ActionDeleteCacheSecurityGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_cache_security_group_error_mapper,
            request_options=request_options,
        )

    async def describe_cache_security_groups(
        self,
        body: ActionDescribeCacheSecurityGroupsRequest | ActionDescribeCacheSecurityGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCacheSecurityGroupsErrorBody]:
        """Returns a list of cache security group descriptions. If a cache security group name is specified, the list
        contains only the description of that group. This applicable only when you have ElastiCache in Classic setup

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCacheSecurityGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCacheSecurityGroupsRequest | ActionDescribeCacheSecurityGroupsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_cache_security_groups_error_mapper,
            request_options=request_options,
        )
