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
from ..errors.create_cache_parameter_group_error import (
    CreateCacheParameterGroupErrorBody,
    create_cache_parameter_group_error_mapper,
)
from ..errors.delete_cache_parameter_group_error import (
    DeleteCacheParameterGroupErrorBody,
    delete_cache_parameter_group_error_mapper,
)
from ..errors.describe_cache_parameter_groups_error import (
    DescribeCacheParameterGroupsErrorBody,
    describe_cache_parameter_groups_error_mapper,
)
from ..errors.modify_cache_parameter_group_error import (
    ModifyCacheParameterGroupErrorBody,
    modify_cache_parameter_group_error_mapper,
)
from ..errors.reset_cache_parameter_group_error import (
    ResetCacheParameterGroupErrorBody,
    reset_cache_parameter_group_error_mapper,
)
from ..models.action_create_cache_parameter_group_request import (
    ActionCreateCacheParameterGroupRequest,
    ActionCreateCacheParameterGroupRequestDict,
)
from ..models.action_delete_cache_parameter_group_request import (
    ActionDeleteCacheParameterGroupRequest,
    ActionDeleteCacheParameterGroupRequestDict,
)
from ..models.action_describe_cache_parameter_groups_request import (
    ActionDescribeCacheParameterGroupsRequest,
    ActionDescribeCacheParameterGroupsRequestDict,
)
from ..models.action_modify_cache_parameter_group_request import (
    ActionModifyCacheParameterGroupRequest,
    ActionModifyCacheParameterGroupRequestDict,
)
from ..models.action_reset_cache_parameter_group_request import (
    ActionResetCacheParameterGroupRequest,
    ActionResetCacheParameterGroupRequestDict,
)
from ..server.server import Server


class CacheParameterGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CacheParameterGroupApiWithRawResponse(client, server, auth)

    def create_cache_parameter_group(
        self,
        body: ActionCreateCacheParameterGroupRequest | ActionCreateCacheParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new Amazon ElastiCache cache parameter group. An ElastiCache cache parameter group is a collection
        of parameters and their values that are applied to all of the nodes in any cluster or replication group using
        the CacheParameterGroup. A newly created CacheParameterGroup is an exact duplicate of the default parameter
        group for the CacheParameterGroupFamily. To customize the newly created CacheParameterGroup you can change the
        values of specific parameters. For more information, see: ModifyCacheParameterGroup in the ElastiCache API
        Reference. Parameters and Parameter Groups in the ElastiCache User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheParameterGroupAlreadyExistsFault; CacheParameterGroupQuotaExceededFault;
                InvalidCacheParameterGroupStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; TagQuotaPerResourceExceeded ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_cache_parameter_group(body, request_options=request_options))

    def delete_cache_parameter_group(
        self,
        body: ActionDeleteCacheParameterGroupRequest | ActionDeleteCacheParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified cache parameter group. You cannot delete a cache parameter group if it is associated
        with any cache clusters. You cannot delete the default cache parameter groups in your account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheParameterGroupNotFoundFault InvalidCacheParameterGroupStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_cache_parameter_group(body, request_options=request_options))

    def describe_cache_parameter_groups(
        self,
        body: ActionDescribeCacheParameterGroupsRequest | ActionDescribeCacheParameterGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of cache parameter group descriptions. If a cache parameter group name is specified, the list
        contains only the descriptions for that group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheParameterGroupNotFoundFault InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_cache_parameter_groups(body, request_options=request_options))

    def modify_cache_parameter_group(
        self,
        body: ActionModifyCacheParameterGroupRequest | ActionModifyCacheParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters of a cache parameter group. You can modify up to 20 parameters in a single request by
        submitting a list parameter name and value pairs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheParameterGroupNotFoundFault InvalidCacheParameterGroupStateFault;
                InvalidGlobalReplicationGroupStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_cache_parameter_group(body, request_options=request_options))

    def reset_cache_parameter_group(
        self,
        body: ActionResetCacheParameterGroupRequest | ActionResetCacheParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters of a cache parameter group to the engine or system default value. You can reset
        specific parameters by submitting a list of parameter names. To reset the entire cache parameter group, specify
        the ResetAllParameters and CacheParameterGroupName parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheParameterGroupNotFoundFault InvalidCacheParameterGroupStateFault;
                InvalidGlobalReplicationGroupStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reset_cache_parameter_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> CacheParameterGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncCacheParameterGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCacheParameterGroupApiWithRawResponse(client, server, auth)

    async def create_cache_parameter_group(
        self,
        body: ActionCreateCacheParameterGroupRequest | ActionCreateCacheParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new Amazon ElastiCache cache parameter group. An ElastiCache cache parameter group is a collection
        of parameters and their values that are applied to all of the nodes in any cluster or replication group using
        the CacheParameterGroup. A newly created CacheParameterGroup is an exact duplicate of the default parameter
        group for the CacheParameterGroupFamily. To customize the newly created CacheParameterGroup you can change the
        values of specific parameters. For more information, see: ModifyCacheParameterGroup in the ElastiCache API
        Reference. Parameters and Parameter Groups in the ElastiCache User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheParameterGroupAlreadyExistsFault; CacheParameterGroupQuotaExceededFault;
                InvalidCacheParameterGroupStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; TagQuotaPerResourceExceeded ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_cache_parameter_group(body, request_options=request_options))

    async def delete_cache_parameter_group(
        self,
        body: ActionDeleteCacheParameterGroupRequest | ActionDeleteCacheParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified cache parameter group. You cannot delete a cache parameter group if it is associated
        with any cache clusters. You cannot delete the default cache parameter groups in your account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheParameterGroupNotFoundFault InvalidCacheParameterGroupStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_cache_parameter_group(body, request_options=request_options))

    async def describe_cache_parameter_groups(
        self,
        body: ActionDescribeCacheParameterGroupsRequest | ActionDescribeCacheParameterGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of cache parameter group descriptions. If a cache parameter group name is specified, the list
        contains only the descriptions for that group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheParameterGroupNotFoundFault InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_cache_parameter_groups(body, request_options=request_options)
        )

    async def modify_cache_parameter_group(
        self,
        body: ActionModifyCacheParameterGroupRequest | ActionModifyCacheParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters of a cache parameter group. You can modify up to 20 parameters in a single request by
        submitting a list parameter name and value pairs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheParameterGroupNotFoundFault InvalidCacheParameterGroupStateFault;
                InvalidGlobalReplicationGroupStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_cache_parameter_group(body, request_options=request_options))

    async def reset_cache_parameter_group(
        self,
        body: ActionResetCacheParameterGroupRequest | ActionResetCacheParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters of a cache parameter group to the engine or system default value. You can reset
        specific parameters by submitting a list of parameter names. To reset the entire cache parameter group, specify
        the ResetAllParameters and CacheParameterGroupName parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheParameterGroupNotFoundFault InvalidCacheParameterGroupStateFault;
                InvalidGlobalReplicationGroupStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reset_cache_parameter_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCacheParameterGroupApiWithRawResponse:
        return self._with_raw_response


class CacheParameterGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cache_parameter_group(
        self,
        body: ActionCreateCacheParameterGroupRequest | ActionCreateCacheParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCacheParameterGroupErrorBody]:
        """Creates a new Amazon ElastiCache cache parameter group. An ElastiCache cache parameter group is a collection
        of parameters and their values that are applied to all of the nodes in any cluster or replication group using
        the CacheParameterGroup. A newly created CacheParameterGroup is an exact duplicate of the default parameter
        group for the CacheParameterGroupFamily. To customize the newly created CacheParameterGroup you can change the
        values of specific parameters. For more information, see: ModifyCacheParameterGroup in the ElastiCache API
        Reference. Parameters and Parameter Groups in the ElastiCache User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCacheParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCacheParameterGroupRequest | ActionCreateCacheParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_cache_parameter_group_error_mapper,
            request_options=request_options,
        )

    def delete_cache_parameter_group(
        self,
        body: ActionDeleteCacheParameterGroupRequest | ActionDeleteCacheParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCacheParameterGroupErrorBody]:
        """Deletes the specified cache parameter group. You cannot delete a cache parameter group if it is associated
        with any cache clusters. You cannot delete the default cache parameter groups in your account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCacheParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteCacheParameterGroupRequest | ActionDeleteCacheParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_cache_parameter_group_error_mapper,
            request_options=request_options,
        )

    def describe_cache_parameter_groups(
        self,
        body: ActionDescribeCacheParameterGroupsRequest | ActionDescribeCacheParameterGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCacheParameterGroupsErrorBody]:
        """Returns a list of cache parameter group descriptions. If a cache parameter group name is specified, the list
        contains only the descriptions for that group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCacheParameterGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCacheParameterGroupsRequest | ActionDescribeCacheParameterGroupsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_cache_parameter_groups_error_mapper,
            request_options=request_options,
        )

    def modify_cache_parameter_group(
        self,
        body: ActionModifyCacheParameterGroupRequest | ActionModifyCacheParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyCacheParameterGroupErrorBody]:
        """Modifies the parameters of a cache parameter group. You can modify up to 20 parameters in a single request by
        submitting a list parameter name and value pairs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyCacheParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyCacheParameterGroupRequest | ActionModifyCacheParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_cache_parameter_group_error_mapper,
            request_options=request_options,
        )

    def reset_cache_parameter_group(
        self,
        body: ActionResetCacheParameterGroupRequest | ActionResetCacheParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResetCacheParameterGroupErrorBody]:
        """Modifies the parameters of a cache parameter group to the engine or system default value. You can reset
        specific parameters by submitting a list of parameter names. To reset the entire cache parameter group, specify
        the ResetAllParameters and CacheParameterGroupName parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetCacheParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetCacheParameterGroupRequest | ActionResetCacheParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reset_cache_parameter_group_error_mapper,
            request_options=request_options,
        )


class AsyncCacheParameterGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cache_parameter_group(
        self,
        body: ActionCreateCacheParameterGroupRequest | ActionCreateCacheParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCacheParameterGroupErrorBody]:
        """Creates a new Amazon ElastiCache cache parameter group. An ElastiCache cache parameter group is a collection
        of parameters and their values that are applied to all of the nodes in any cluster or replication group using
        the CacheParameterGroup. A newly created CacheParameterGroup is an exact duplicate of the default parameter
        group for the CacheParameterGroupFamily. To customize the newly created CacheParameterGroup you can change the
        values of specific parameters. For more information, see: ModifyCacheParameterGroup in the ElastiCache API
        Reference. Parameters and Parameter Groups in the ElastiCache User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCacheParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCacheParameterGroupRequest | ActionCreateCacheParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_cache_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def delete_cache_parameter_group(
        self,
        body: ActionDeleteCacheParameterGroupRequest | ActionDeleteCacheParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCacheParameterGroupErrorBody]:
        """Deletes the specified cache parameter group. You cannot delete a cache parameter group if it is associated
        with any cache clusters. You cannot delete the default cache parameter groups in your account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCacheParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteCacheParameterGroupRequest | ActionDeleteCacheParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_cache_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def describe_cache_parameter_groups(
        self,
        body: ActionDescribeCacheParameterGroupsRequest | ActionDescribeCacheParameterGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCacheParameterGroupsErrorBody]:
        """Returns a list of cache parameter group descriptions. If a cache parameter group name is specified, the list
        contains only the descriptions for that group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCacheParameterGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCacheParameterGroupsRequest | ActionDescribeCacheParameterGroupsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_cache_parameter_groups_error_mapper,
            request_options=request_options,
        )

    async def modify_cache_parameter_group(
        self,
        body: ActionModifyCacheParameterGroupRequest | ActionModifyCacheParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyCacheParameterGroupErrorBody]:
        """Modifies the parameters of a cache parameter group. You can modify up to 20 parameters in a single request by
        submitting a list parameter name and value pairs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyCacheParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyCacheParameterGroupRequest | ActionModifyCacheParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_cache_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def reset_cache_parameter_group(
        self,
        body: ActionResetCacheParameterGroupRequest | ActionResetCacheParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResetCacheParameterGroupErrorBody]:
        """Modifies the parameters of a cache parameter group to the engine or system default value. You can reset
        specific parameters by submitting a list of parameter names. To reset the entire cache parameter group, specify
        the ResetAllParameters and CacheParameterGroupName parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetCacheParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetCacheParameterGroupRequest | ActionResetCacheParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reset_cache_parameter_group_error_mapper,
            request_options=request_options,
        )
