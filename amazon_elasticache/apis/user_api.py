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
from ..errors.create_user_error import CreateUserErrorBody, create_user_error_mapper
from ..errors.delete_user_error import DeleteUserErrorBody, delete_user_error_mapper
from ..errors.describe_users_error import DescribeUsersErrorBody, describe_users_error_mapper
from ..errors.modify_user_error import ModifyUserErrorBody, modify_user_error_mapper
from ..models.action_create_user_request import ActionCreateUserRequest, ActionCreateUserRequestDict
from ..models.action_delete_user_request import ActionDeleteUserRequest, ActionDeleteUserRequestDict
from ..models.action_describe_users_request import ActionDescribeUsersRequest, ActionDescribeUsersRequestDict
from ..models.action_modify_user_request import ActionModifyUserRequest, ActionModifyUserRequestDict
from ..server.server import Server


class UserApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UserApiWithRawResponse(client, server, auth)

    def create_user(
        self,
        body: ActionCreateUserRequest | ActionCreateUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user. For more information, see
        Using Role Based Access Control (RBAC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateUserNameFault; InvalidParameterCombinationException; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault; TagQuotaPerResourceExceeded; UserAlreadyExistsFault;
                UserQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_user(body, request_options=request_options))

    def delete_user(
        self,
        body: ActionDeleteUserRequest | ActionDeleteUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user. The user will be removed
        from all user groups and in turn removed from all replication groups. For more information, see Using Role Based
        Access Control (RBAC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DefaultUserAssociatedToUserGroupFault; InvalidParameterValueException; InvalidUserStateFault;
                ServiceLinkedRoleNotFoundFault UserNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_user(body, request_options=request_options))

    def describe_users(
        self,
        body: ActionDescribeUsersRequest | ActionDescribeUsersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; ServiceLinkedRoleNotFoundFault UserNotFoundFault ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.describe_users(body, request_options=request_options))

    def modify_user(
        self,
        body: ActionModifyUserRequest | ActionModifyUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Changes user password(s) and/or access string.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException; InvalidUserStateFault;
                ServiceLinkedRoleNotFoundFault UserNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_user(body, request_options=request_options))

    @property
    def with_raw_response(self) -> UserApiWithRawResponse:
        return self._with_raw_response


class AsyncUserApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUserApiWithRawResponse(client, server, auth)

    async def create_user(
        self,
        body: ActionCreateUserRequest | ActionCreateUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user. For more information, see
        Using Role Based Access Control (RBAC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateUserNameFault; InvalidParameterCombinationException; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault; TagQuotaPerResourceExceeded; UserAlreadyExistsFault;
                UserQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_user(body, request_options=request_options))

    async def delete_user(
        self,
        body: ActionDeleteUserRequest | ActionDeleteUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user. The user will be removed
        from all user groups and in turn removed from all replication groups. For more information, see Using Role Based
        Access Control (RBAC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DefaultUserAssociatedToUserGroupFault; InvalidParameterValueException; InvalidUserStateFault;
                ServiceLinkedRoleNotFoundFault UserNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_user(body, request_options=request_options))

    async def describe_users(
        self,
        body: ActionDescribeUsersRequest | ActionDescribeUsersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; ServiceLinkedRoleNotFoundFault UserNotFoundFault ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_users(body, request_options=request_options))

    async def modify_user(
        self,
        body: ActionModifyUserRequest | ActionModifyUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Changes user password(s) and/or access string.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException; InvalidUserStateFault;
                ServiceLinkedRoleNotFoundFault UserNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_user(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUserApiWithRawResponse:
        return self._with_raw_response


class UserApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_user(
        self,
        body: ActionCreateUserRequest | ActionCreateUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateUserErrorBody]:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user. For more information, see
        Using Role Based Access Control (RBAC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateUserRequest | ActionCreateUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_user_error_mapper,
            request_options=request_options,
        )

    def delete_user(
        self,
        body: ActionDeleteUserRequest | ActionDeleteUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserErrorBody]:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user. The user will be removed
        from all user groups and in turn removed from all replication groups. For more information, see Using Role Based
        Access Control (RBAC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteUserRequest | ActionDeleteUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    def describe_users(
        self,
        body: ActionDescribeUsersRequest | ActionDescribeUsersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeUsersErrorBody]:
        """Returns a list of users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeUsers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeUsersRequest | ActionDescribeUsersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_users_error_mapper,
            request_options=request_options,
        )

    def modify_user(
        self,
        body: ActionModifyUserRequest | ActionModifyUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyUserErrorBody]:
        """Changes user password(s) and/or access string.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyUserRequest | ActionModifyUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_user_error_mapper,
            request_options=request_options,
        )


class AsyncUserApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_user(
        self,
        body: ActionCreateUserRequest | ActionCreateUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateUserErrorBody]:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user. For more information, see
        Using Role Based Access Control (RBAC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateUserRequest | ActionCreateUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_user_error_mapper,
            request_options=request_options,
        )

    async def delete_user(
        self,
        body: ActionDeleteUserRequest | ActionDeleteUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserErrorBody]:
        """For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user. The user will be removed
        from all user groups and in turn removed from all replication groups. For more information, see Using Role Based
        Access Control (RBAC).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteUserRequest | ActionDeleteUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    async def describe_users(
        self,
        body: ActionDescribeUsersRequest | ActionDescribeUsersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeUsersErrorBody]:
        """Returns a list of users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeUsers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeUsersRequest | ActionDescribeUsersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_users_error_mapper,
            request_options=request_options,
        )

    async def modify_user(
        self,
        body: ActionModifyUserRequest | ActionModifyUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyUserErrorBody]:
        """Changes user password(s) and/or access string.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyUserRequest | ActionModifyUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_user_error_mapper,
            request_options=request_options,
        )
