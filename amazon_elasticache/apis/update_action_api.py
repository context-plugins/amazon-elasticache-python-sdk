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
from ..errors.batch_apply_update_action_error import (
    BatchApplyUpdateActionErrorBody,
    batch_apply_update_action_error_mapper,
)
from ..errors.batch_stop_update_action_error import (
    BatchStopUpdateActionErrorBody,
    batch_stop_update_action_error_mapper,
)
from ..errors.describe_update_actions_error import DescribeUpdateActionsErrorBody, describe_update_actions_error_mapper
from ..models.action_batch_apply_update_action_request import (
    ActionBatchApplyUpdateActionRequest,
    ActionBatchApplyUpdateActionRequestDict,
)
from ..models.action_batch_stop_update_action_request import (
    ActionBatchStopUpdateActionRequest,
    ActionBatchStopUpdateActionRequestDict,
)
from ..models.action_describe_update_actions_request import (
    ActionDescribeUpdateActionsRequest,
    ActionDescribeUpdateActionsRequestDict,
)
from ..server.server import Server


class UpdateActionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UpdateActionApiWithRawResponse(client, server, auth)

    def batch_apply_update_action(
        self,
        body: ActionBatchApplyUpdateActionRequest | ActionBatchApplyUpdateActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Apply the service update. For more information on service updates and applying them, see Applying Service
        Updates.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ServiceUpdateNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_apply_update_action(body, request_options=request_options))

    def batch_stop_update_action(
        self,
        body: ActionBatchStopUpdateActionRequest | ActionBatchStopUpdateActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Stop the service update. For more information on service updates and stopping them, see Stopping Service
        Updates.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ServiceUpdateNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_stop_update_action(body, request_options=request_options))

    def describe_update_actions(
        self,
        body: ActionDescribeUpdateActionsRequest | ActionDescribeUpdateActionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details of the update actions

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_update_actions(body, request_options=request_options))

    @property
    def with_raw_response(self) -> UpdateActionApiWithRawResponse:
        return self._with_raw_response


class AsyncUpdateActionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUpdateActionApiWithRawResponse(client, server, auth)

    async def batch_apply_update_action(
        self,
        body: ActionBatchApplyUpdateActionRequest | ActionBatchApplyUpdateActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Apply the service update. For more information on service updates and applying them, see Applying Service
        Updates.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ServiceUpdateNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.batch_apply_update_action(body, request_options=request_options))

    async def batch_stop_update_action(
        self,
        body: ActionBatchStopUpdateActionRequest | ActionBatchStopUpdateActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stop the service update. For more information on service updates and stopping them, see Stopping Service
        Updates.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ServiceUpdateNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.batch_stop_update_action(body, request_options=request_options))

    async def describe_update_actions(
        self,
        body: ActionDescribeUpdateActionsRequest | ActionDescribeUpdateActionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details of the update actions

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_update_actions(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUpdateActionApiWithRawResponse:
        return self._with_raw_response


class UpdateActionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_apply_update_action(
        self,
        body: ActionBatchApplyUpdateActionRequest | ActionBatchApplyUpdateActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchApplyUpdateActionErrorBody]:
        """Apply the service update. For more information on service updates and applying them, see Applying Service
        Updates.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BatchApplyUpdateAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionBatchApplyUpdateActionRequest | ActionBatchApplyUpdateActionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_apply_update_action_error_mapper,
            request_options=request_options,
        )

    def batch_stop_update_action(
        self,
        body: ActionBatchStopUpdateActionRequest | ActionBatchStopUpdateActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchStopUpdateActionErrorBody]:
        """Stop the service update. For more information on service updates and stopping them, see Stopping Service
        Updates.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BatchStopUpdateAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionBatchStopUpdateActionRequest | ActionBatchStopUpdateActionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_stop_update_action_error_mapper,
            request_options=request_options,
        )

    def describe_update_actions(
        self,
        body: ActionDescribeUpdateActionsRequest | ActionDescribeUpdateActionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeUpdateActionsErrorBody]:
        """Returns details of the update actions

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeUpdateActions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeUpdateActionsRequest | ActionDescribeUpdateActionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_update_actions_error_mapper,
            request_options=request_options,
        )


class AsyncUpdateActionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_apply_update_action(
        self,
        body: ActionBatchApplyUpdateActionRequest | ActionBatchApplyUpdateActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchApplyUpdateActionErrorBody]:
        """Apply the service update. For more information on service updates and applying them, see Applying Service
        Updates.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BatchApplyUpdateAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionBatchApplyUpdateActionRequest | ActionBatchApplyUpdateActionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_apply_update_action_error_mapper,
            request_options=request_options,
        )

    async def batch_stop_update_action(
        self,
        body: ActionBatchStopUpdateActionRequest | ActionBatchStopUpdateActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchStopUpdateActionErrorBody]:
        """Stop the service update. For more information on service updates and stopping them, see Stopping Service
        Updates.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BatchStopUpdateAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionBatchStopUpdateActionRequest | ActionBatchStopUpdateActionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_stop_update_action_error_mapper,
            request_options=request_options,
        )

    async def describe_update_actions(
        self,
        body: ActionDescribeUpdateActionsRequest | ActionDescribeUpdateActionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeUpdateActionsErrorBody]:
        """Returns details of the update actions

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeUpdateActions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeUpdateActionsRequest | ActionDescribeUpdateActionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_update_actions_error_mapper,
            request_options=request_options,
        )
