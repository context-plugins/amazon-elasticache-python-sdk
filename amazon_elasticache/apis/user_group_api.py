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
from ..errors.create_user_group_error import CreateUserGroupErrorBody, create_user_group_error_mapper
from ..errors.delete_user_group_error import DeleteUserGroupErrorBody, delete_user_group_error_mapper
from ..errors.describe_user_groups_error import DescribeUserGroupsErrorBody, describe_user_groups_error_mapper
from ..errors.modify_user_group_error import ModifyUserGroupErrorBody, modify_user_group_error_mapper
from ..models.action_create_user_group_request import ActionCreateUserGroupRequest, ActionCreateUserGroupRequestDict
from ..models.action_delete_user_group_request import ActionDeleteUserGroupRequest, ActionDeleteUserGroupRequestDict
from ..models.action_describe_user_groups_request import (
    ActionDescribeUserGroupsRequest,
    ActionDescribeUserGroupsRequestDict,
)
from ..models.action_modify_user_group_request import ActionModifyUserGroupRequest, ActionModifyUserGroupRequestDict
from ..server.server import Server


class UserGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UserGroupApiWithRawResponse(client, server, auth)

    def create_user_group(
        self,
        body: ActionCreateUserGroupRequest | ActionCreateUserGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user group. For more information,
        see Using Role Based Access Control (RBAC)

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DefaultUserRequired; DuplicateUserNameFault; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault; TagQuotaPerResourceExceeded; UserGroupAlreadyExistsFault;
                UserGroupQuotaExceededFault UserNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_user_group(body, request_options=request_options))

    def delete_user_group(
        self,
        body: ActionDeleteUserGroupRequest | ActionDeleteUserGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user group. The user group must
        first be disassociated from the replication group before it can be deleted. For more information, see Using Role
        Based Access Control (RBAC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidUserGroupStateFault; ServiceLinkedRoleNotFoundFault
                UserGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_user_group(body, request_options=request_options))

    def describe_user_groups(
        self,
        body: ActionDescribeUserGroupsRequest | ActionDescribeUserGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of user groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; ServiceLinkedRoleNotFoundFault UserGroupNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_user_groups(body, request_options=request_options))

    def modify_user_group(
        self,
        body: ActionModifyUserGroupRequest | ActionModifyUserGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the list of users that belong to the user group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DefaultUserRequired; DuplicateUserNameFault; InvalidParameterCombinationException;
                InvalidParameterValueException; InvalidUserGroupStateFault; ServiceLinkedRoleNotFoundFault
                UserGroupNotFoundFault; UserNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_user_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> UserGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncUserGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUserGroupApiWithRawResponse(client, server, auth)

    async def create_user_group(
        self,
        body: ActionCreateUserGroupRequest | ActionCreateUserGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user group. For more information,
        see Using Role Based Access Control (RBAC)

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DefaultUserRequired; DuplicateUserNameFault; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault; TagQuotaPerResourceExceeded; UserGroupAlreadyExistsFault;
                UserGroupQuotaExceededFault UserNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_user_group(body, request_options=request_options))

    async def delete_user_group(
        self,
        body: ActionDeleteUserGroupRequest | ActionDeleteUserGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user group. The user group must
        first be disassociated from the replication group before it can be deleted. For more information, see Using Role
        Based Access Control (RBAC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidUserGroupStateFault; ServiceLinkedRoleNotFoundFault
                UserGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_user_group(body, request_options=request_options))

    async def describe_user_groups(
        self,
        body: ActionDescribeUserGroupsRequest | ActionDescribeUserGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of user groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; ServiceLinkedRoleNotFoundFault UserGroupNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_user_groups(body, request_options=request_options))

    async def modify_user_group(
        self,
        body: ActionModifyUserGroupRequest | ActionModifyUserGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the list of users that belong to the user group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DefaultUserRequired; DuplicateUserNameFault; InvalidParameterCombinationException;
                InvalidParameterValueException; InvalidUserGroupStateFault; ServiceLinkedRoleNotFoundFault
                UserGroupNotFoundFault; UserNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_user_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUserGroupApiWithRawResponse:
        return self._with_raw_response


class UserGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_user_group(
        self,
        body: ActionCreateUserGroupRequest | ActionCreateUserGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateUserGroupErrorBody]:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user group. For more information,
        see Using Role Based Access Control (RBAC)

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateUserGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateUserGroupRequest | ActionCreateUserGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_user_group_error_mapper,
            request_options=request_options,
        )

    def delete_user_group(
        self,
        body: ActionDeleteUserGroupRequest | ActionDeleteUserGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserGroupErrorBody]:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user group. The user group must
        first be disassociated from the replication group before it can be deleted. For more information, see Using Role
        Based Access Control (RBAC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteUserGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteUserGroupRequest | ActionDeleteUserGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_user_group_error_mapper,
            request_options=request_options,
        )

    def describe_user_groups(
        self,
        body: ActionDescribeUserGroupsRequest | ActionDescribeUserGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeUserGroupsErrorBody]:
        """Returns a list of user groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeUserGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeUserGroupsRequest | ActionDescribeUserGroupsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_user_groups_error_mapper,
            request_options=request_options,
        )

    def modify_user_group(
        self,
        body: ActionModifyUserGroupRequest | ActionModifyUserGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyUserGroupErrorBody]:
        """Changes the list of users that belong to the user group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyUserGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyUserGroupRequest | ActionModifyUserGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_user_group_error_mapper,
            request_options=request_options,
        )


class AsyncUserGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_user_group(
        self,
        body: ActionCreateUserGroupRequest | ActionCreateUserGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateUserGroupErrorBody]:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user group. For more information,
        see Using Role Based Access Control (RBAC)

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateUserGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateUserGroupRequest | ActionCreateUserGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_user_group_error_mapper,
            request_options=request_options,
        )

    async def delete_user_group(
        self,
        body: ActionDeleteUserGroupRequest | ActionDeleteUserGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserGroupErrorBody]:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user group. The user group must
        first be disassociated from the replication group before it can be deleted. For more information, see Using Role
        Based Access Control (RBAC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteUserGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteUserGroupRequest | ActionDeleteUserGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_user_group_error_mapper,
            request_options=request_options,
        )

    async def describe_user_groups(
        self,
        body: ActionDescribeUserGroupsRequest | ActionDescribeUserGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeUserGroupsErrorBody]:
        """Returns a list of user groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeUserGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeUserGroupsRequest | ActionDescribeUserGroupsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_user_groups_error_mapper,
            request_options=request_options,
        )

    async def modify_user_group(
        self,
        body: ActionModifyUserGroupRequest | ActionModifyUserGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyUserGroupErrorBody]:
        """Changes the list of users that belong to the user group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyUserGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyUserGroupRequest | ActionModifyUserGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_user_group_error_mapper,
            request_options=request_options,
        )
