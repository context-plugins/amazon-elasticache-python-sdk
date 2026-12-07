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
from ..errors.create_serverless_cache_error import CreateServerlessCacheErrorBody, create_serverless_cache_error_mapper
from ..errors.delete_serverless_cache_error import DeleteServerlessCacheErrorBody, delete_serverless_cache_error_mapper
from ..errors.describe_serverless_caches_error import (
    DescribeServerlessCachesErrorBody,
    describe_serverless_caches_error_mapper,
)
from ..errors.modify_serverless_cache_error import ModifyServerlessCacheErrorBody, modify_serverless_cache_error_mapper
from ..models.action_create_serverless_cache_request import (
    ActionCreateServerlessCacheRequest,
    ActionCreateServerlessCacheRequestDict,
)
from ..models.action_delete_serverless_cache_request import (
    ActionDeleteServerlessCacheRequest,
    ActionDeleteServerlessCacheRequestDict,
)
from ..models.action_describe_serverless_caches_request import (
    ActionDescribeServerlessCachesRequest,
    ActionDescribeServerlessCachesRequestDict,
)
from ..models.action_modify_serverless_cache_request import (
    ActionModifyServerlessCacheRequest,
    ActionModifyServerlessCacheRequestDict,
)
from ..server.server import Server


class ServerlessCacheApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ServerlessCacheApiWithRawResponse(client, server, auth)

    def create_serverless_cache(
        self,
        body: ActionCreateServerlessCacheRequest | ActionCreateServerlessCacheRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a serverless cache.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCredentialsException InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidServerlessCacheStateFault; InvalidUserGroupStateFault; ServerlessCacheAlreadyExistsFault;
                ServerlessCacheQuotaForCustomerExceededFault; ServiceLinkedRoleNotFoundFault;
                TagQuotaPerResourceExceeded ServerlessCacheNotFoundFault; UserGroupNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_serverless_cache(body, request_options=request_options))

    def delete_serverless_cache(
        self,
        body: ActionDeleteServerlessCacheRequest | ActionDeleteServerlessCacheRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specified existing serverless cache. CreateServerlessCacheSnapshot permission is required to create
        a final snapshot. Without this permission, the API call will fail with an Access Denied exception.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCredentialsException InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidServerlessCacheStateFault; ServerlessCacheSnapshotAlreadyExistsFault;
                ServiceLinkedRoleNotFoundFault ServerlessCacheNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_serverless_cache(body, request_options=request_options))

    def describe_serverless_caches(
        self,
        body: ActionDescribeServerlessCachesRequest | ActionDescribeServerlessCachesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a specific serverless cache. If no identifier is specified, then the API returns
        information on all the serverless caches belonging to this Amazon Web Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ServerlessCacheNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_serverless_caches(body, request_options=request_options))

    def modify_serverless_cache(
        self,
        body: ActionModifyServerlessCacheRequest | ActionModifyServerlessCacheRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API modifies the attributes of a serverless cache.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCredentialsException InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidServerlessCacheStateFault; InvalidUserGroupStateFault; ServiceLinkedRoleNotFoundFault
                ServerlessCacheNotFoundFault; UserGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_serverless_cache(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ServerlessCacheApiWithRawResponse:
        return self._with_raw_response


class AsyncServerlessCacheApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncServerlessCacheApiWithRawResponse(client, server, auth)

    async def create_serverless_cache(
        self,
        body: ActionCreateServerlessCacheRequest | ActionCreateServerlessCacheRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a serverless cache.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCredentialsException InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidServerlessCacheStateFault; InvalidUserGroupStateFault; ServerlessCacheAlreadyExistsFault;
                ServerlessCacheQuotaForCustomerExceededFault; ServiceLinkedRoleNotFoundFault;
                TagQuotaPerResourceExceeded ServerlessCacheNotFoundFault; UserGroupNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_serverless_cache(body, request_options=request_options))

    async def delete_serverless_cache(
        self,
        body: ActionDeleteServerlessCacheRequest | ActionDeleteServerlessCacheRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specified existing serverless cache. CreateServerlessCacheSnapshot permission is required to create
        a final snapshot. Without this permission, the API call will fail with an Access Denied exception.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCredentialsException InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidServerlessCacheStateFault; ServerlessCacheSnapshotAlreadyExistsFault;
                ServiceLinkedRoleNotFoundFault ServerlessCacheNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_serverless_cache(body, request_options=request_options))

    async def describe_serverless_caches(
        self,
        body: ActionDescribeServerlessCachesRequest | ActionDescribeServerlessCachesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a specific serverless cache. If no identifier is specified, then the API returns
        information on all the serverless caches belonging to this Amazon Web Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ServerlessCacheNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_serverless_caches(body, request_options=request_options))

    async def modify_serverless_cache(
        self,
        body: ActionModifyServerlessCacheRequest | ActionModifyServerlessCacheRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API modifies the attributes of a serverless cache.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCredentialsException InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidServerlessCacheStateFault; InvalidUserGroupStateFault; ServiceLinkedRoleNotFoundFault
                ServerlessCacheNotFoundFault; UserGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_serverless_cache(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncServerlessCacheApiWithRawResponse:
        return self._with_raw_response


class ServerlessCacheApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_serverless_cache(
        self,
        body: ActionCreateServerlessCacheRequest | ActionCreateServerlessCacheRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateServerlessCacheErrorBody]:
        """Creates a serverless cache.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateServerlessCache"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateServerlessCacheRequest | ActionCreateServerlessCacheRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_serverless_cache_error_mapper,
            request_options=request_options,
        )

    def delete_serverless_cache(
        self,
        body: ActionDeleteServerlessCacheRequest | ActionDeleteServerlessCacheRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServerlessCacheErrorBody]:
        """Deletes a specified existing serverless cache. CreateServerlessCacheSnapshot permission is required to create
        a final snapshot. Without this permission, the API call will fail with an Access Denied exception.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteServerlessCache"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteServerlessCacheRequest | ActionDeleteServerlessCacheRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_serverless_cache_error_mapper,
            request_options=request_options,
        )

    def describe_serverless_caches(
        self,
        body: ActionDescribeServerlessCachesRequest | ActionDescribeServerlessCachesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServerlessCachesErrorBody]:
        """Returns information about a specific serverless cache. If no identifier is specified, then the API returns
        information on all the serverless caches belonging to this Amazon Web Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeServerlessCaches"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeServerlessCachesRequest | ActionDescribeServerlessCachesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_serverless_caches_error_mapper,
            request_options=request_options,
        )

    def modify_serverless_cache(
        self,
        body: ActionModifyServerlessCacheRequest | ActionModifyServerlessCacheRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyServerlessCacheErrorBody]:
        """This API modifies the attributes of a serverless cache.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyServerlessCache"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyServerlessCacheRequest | ActionModifyServerlessCacheRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_serverless_cache_error_mapper,
            request_options=request_options,
        )


class AsyncServerlessCacheApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_serverless_cache(
        self,
        body: ActionCreateServerlessCacheRequest | ActionCreateServerlessCacheRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateServerlessCacheErrorBody]:
        """Creates a serverless cache.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateServerlessCache"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateServerlessCacheRequest | ActionCreateServerlessCacheRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_serverless_cache_error_mapper,
            request_options=request_options,
        )

    async def delete_serverless_cache(
        self,
        body: ActionDeleteServerlessCacheRequest | ActionDeleteServerlessCacheRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServerlessCacheErrorBody]:
        """Deletes a specified existing serverless cache. CreateServerlessCacheSnapshot permission is required to create
        a final snapshot. Without this permission, the API call will fail with an Access Denied exception.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteServerlessCache"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteServerlessCacheRequest | ActionDeleteServerlessCacheRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_serverless_cache_error_mapper,
            request_options=request_options,
        )

    async def describe_serverless_caches(
        self,
        body: ActionDescribeServerlessCachesRequest | ActionDescribeServerlessCachesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServerlessCachesErrorBody]:
        """Returns information about a specific serverless cache. If no identifier is specified, then the API returns
        information on all the serverless caches belonging to this Amazon Web Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeServerlessCaches"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeServerlessCachesRequest | ActionDescribeServerlessCachesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_serverless_caches_error_mapper,
            request_options=request_options,
        )

    async def modify_serverless_cache(
        self,
        body: ActionModifyServerlessCacheRequest | ActionModifyServerlessCacheRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyServerlessCacheErrorBody]:
        """This API modifies the attributes of a serverless cache.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyServerlessCache"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyServerlessCacheRequest | ActionModifyServerlessCacheRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_serverless_cache_error_mapper,
            request_options=request_options,
        )
