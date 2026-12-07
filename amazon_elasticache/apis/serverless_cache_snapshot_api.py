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
from ..errors.create_serverless_cache_snapshot_error import (
    CreateServerlessCacheSnapshotErrorBody,
    create_serverless_cache_snapshot_error_mapper,
)
from ..errors.delete_serverless_cache_snapshot_error import (
    DeleteServerlessCacheSnapshotErrorBody,
    delete_serverless_cache_snapshot_error_mapper,
)
from ..errors.describe_serverless_cache_snapshots_error import (
    DescribeServerlessCacheSnapshotsErrorBody,
    describe_serverless_cache_snapshots_error_mapper,
)
from ..errors.export_serverless_cache_snapshot_error import (
    ExportServerlessCacheSnapshotErrorBody,
    export_serverless_cache_snapshot_error_mapper,
)
from ..models.action_create_serverless_cache_snapshot_request import (
    ActionCreateServerlessCacheSnapshotRequest,
    ActionCreateServerlessCacheSnapshotRequestDict,
)
from ..models.action_delete_serverless_cache_snapshot_request import (
    ActionDeleteServerlessCacheSnapshotRequest,
    ActionDeleteServerlessCacheSnapshotRequestDict,
)
from ..models.action_describe_serverless_cache_snapshots_request import (
    ActionDescribeServerlessCacheSnapshotsRequest,
    ActionDescribeServerlessCacheSnapshotsRequestDict,
)
from ..models.action_export_serverless_cache_snapshot_request import (
    ActionExportServerlessCacheSnapshotRequest,
    ActionExportServerlessCacheSnapshotRequestDict,
)
from ..server.server import Server


class ServerlessCacheSnapshotApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ServerlessCacheSnapshotApiWithRawResponse(client, server, auth)

    def create_serverless_cache_snapshot(
        self,
        body: ActionCreateServerlessCacheSnapshotRequest | ActionCreateServerlessCacheSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API creates a copy of an entire ServerlessCache at a specific moment in time. Available for Valkey,
        Redis OSS and Serverless Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidServerlessCacheStateFault; ServerlessCacheSnapshotAlreadyExistsFault;
                ServerlessCacheSnapshotQuotaExceededFault; ServiceLinkedRoleNotFoundFault; TagQuotaPerResourceExceeded
                ServerlessCacheNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_serverless_cache_snapshot(body, request_options=request_options))

    def delete_serverless_cache_snapshot(
        self,
        body: ActionDeleteServerlessCacheSnapshotRequest | ActionDeleteServerlessCacheSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing serverless cache snapshot. Available for Valkey, Redis OSS and Serverless Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidServerlessCacheSnapshotStateFault;
                ServiceLinkedRoleNotFoundFault ServerlessCacheSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_serverless_cache_snapshot(body, request_options=request_options))

    def describe_serverless_cache_snapshots(
        self,
        body: ActionDescribeServerlessCacheSnapshotsRequest | ActionDescribeServerlessCacheSnapshotsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about serverless cache snapshots. By default, this API lists all of the customer’s
        serverless cache snapshots. It can also describe a single serverless cache snapshot, or the snapshots associated
        with a particular serverless cache. Available for Valkey, Redis OSS and Serverless Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ServerlessCacheNotFoundFault;
                ServerlessCacheSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_serverless_cache_snapshots(body, request_options=request_options)
        )

    def export_serverless_cache_snapshot(
        self,
        body: ActionExportServerlessCacheSnapshotRequest | ActionExportServerlessCacheSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides the functionality to export the serverless cache snapshot data to Amazon S3. Available for Valkey
        and Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidServerlessCacheSnapshotStateFault;
                ServiceLinkedRoleNotFoundFault ServerlessCacheSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.export_serverless_cache_snapshot(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ServerlessCacheSnapshotApiWithRawResponse:
        return self._with_raw_response


class AsyncServerlessCacheSnapshotApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncServerlessCacheSnapshotApiWithRawResponse(client, server, auth)

    async def create_serverless_cache_snapshot(
        self,
        body: ActionCreateServerlessCacheSnapshotRequest | ActionCreateServerlessCacheSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API creates a copy of an entire ServerlessCache at a specific moment in time. Available for Valkey,
        Redis OSS and Serverless Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidServerlessCacheStateFault; ServerlessCacheSnapshotAlreadyExistsFault;
                ServerlessCacheSnapshotQuotaExceededFault; ServiceLinkedRoleNotFoundFault; TagQuotaPerResourceExceeded
                ServerlessCacheNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_serverless_cache_snapshot(body, request_options=request_options)
        )

    async def delete_serverless_cache_snapshot(
        self,
        body: ActionDeleteServerlessCacheSnapshotRequest | ActionDeleteServerlessCacheSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing serverless cache snapshot. Available for Valkey, Redis OSS and Serverless Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidServerlessCacheSnapshotStateFault;
                ServiceLinkedRoleNotFoundFault ServerlessCacheSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_serverless_cache_snapshot(body, request_options=request_options)
        )

    async def describe_serverless_cache_snapshots(
        self,
        body: ActionDescribeServerlessCacheSnapshotsRequest | ActionDescribeServerlessCacheSnapshotsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about serverless cache snapshots. By default, this API lists all of the customer’s
        serverless cache snapshots. It can also describe a single serverless cache snapshot, or the snapshots associated
        with a particular serverless cache. Available for Valkey, Redis OSS and Serverless Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ServerlessCacheNotFoundFault;
                ServerlessCacheSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_serverless_cache_snapshots(body, request_options=request_options)
        )

    async def export_serverless_cache_snapshot(
        self,
        body: ActionExportServerlessCacheSnapshotRequest | ActionExportServerlessCacheSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides the functionality to export the serverless cache snapshot data to Amazon S3. Available for Valkey
        and Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidServerlessCacheSnapshotStateFault;
                ServiceLinkedRoleNotFoundFault ServerlessCacheSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.export_serverless_cache_snapshot(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncServerlessCacheSnapshotApiWithRawResponse:
        return self._with_raw_response


class ServerlessCacheSnapshotApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_serverless_cache_snapshot(
        self,
        body: ActionCreateServerlessCacheSnapshotRequest | ActionCreateServerlessCacheSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateServerlessCacheSnapshotErrorBody]:
        """This API creates a copy of an entire ServerlessCache at a specific moment in time. Available for Valkey,
        Redis OSS and Serverless Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateServerlessCacheSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateServerlessCacheSnapshotRequest | ActionCreateServerlessCacheSnapshotRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_serverless_cache_snapshot_error_mapper,
            request_options=request_options,
        )

    def delete_serverless_cache_snapshot(
        self,
        body: ActionDeleteServerlessCacheSnapshotRequest | ActionDeleteServerlessCacheSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServerlessCacheSnapshotErrorBody]:
        """Deletes an existing serverless cache snapshot. Available for Valkey, Redis OSS and Serverless Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteServerlessCacheSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteServerlessCacheSnapshotRequest | ActionDeleteServerlessCacheSnapshotRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_serverless_cache_snapshot_error_mapper,
            request_options=request_options,
        )

    def describe_serverless_cache_snapshots(
        self,
        body: ActionDescribeServerlessCacheSnapshotsRequest | ActionDescribeServerlessCacheSnapshotsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServerlessCacheSnapshotsErrorBody]:
        """Returns information about serverless cache snapshots. By default, this API lists all of the customer’s
        serverless cache snapshots. It can also describe a single serverless cache snapshot, or the snapshots associated
        with a particular serverless cache. Available for Valkey, Redis OSS and Serverless Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeServerlessCacheSnapshots"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeServerlessCacheSnapshotsRequest | ActionDescribeServerlessCacheSnapshotsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_serverless_cache_snapshots_error_mapper,
            request_options=request_options,
        )

    def export_serverless_cache_snapshot(
        self,
        body: ActionExportServerlessCacheSnapshotRequest | ActionExportServerlessCacheSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportServerlessCacheSnapshotErrorBody]:
        """Provides the functionality to export the serverless cache snapshot data to Amazon S3. Available for Valkey
        and Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExportServerlessCacheSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionExportServerlessCacheSnapshotRequest | ActionExportServerlessCacheSnapshotRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_serverless_cache_snapshot_error_mapper,
            request_options=request_options,
        )


class AsyncServerlessCacheSnapshotApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_serverless_cache_snapshot(
        self,
        body: ActionCreateServerlessCacheSnapshotRequest | ActionCreateServerlessCacheSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateServerlessCacheSnapshotErrorBody]:
        """This API creates a copy of an entire ServerlessCache at a specific moment in time. Available for Valkey,
        Redis OSS and Serverless Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateServerlessCacheSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateServerlessCacheSnapshotRequest | ActionCreateServerlessCacheSnapshotRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_serverless_cache_snapshot_error_mapper,
            request_options=request_options,
        )

    async def delete_serverless_cache_snapshot(
        self,
        body: ActionDeleteServerlessCacheSnapshotRequest | ActionDeleteServerlessCacheSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServerlessCacheSnapshotErrorBody]:
        """Deletes an existing serverless cache snapshot. Available for Valkey, Redis OSS and Serverless Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteServerlessCacheSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteServerlessCacheSnapshotRequest | ActionDeleteServerlessCacheSnapshotRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_serverless_cache_snapshot_error_mapper,
            request_options=request_options,
        )

    async def describe_serverless_cache_snapshots(
        self,
        body: ActionDescribeServerlessCacheSnapshotsRequest | ActionDescribeServerlessCacheSnapshotsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServerlessCacheSnapshotsErrorBody]:
        """Returns information about serverless cache snapshots. By default, this API lists all of the customer’s
        serverless cache snapshots. It can also describe a single serverless cache snapshot, or the snapshots associated
        with a particular serverless cache. Available for Valkey, Redis OSS and Serverless Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeServerlessCacheSnapshots"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeServerlessCacheSnapshotsRequest | ActionDescribeServerlessCacheSnapshotsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_serverless_cache_snapshots_error_mapper,
            request_options=request_options,
        )

    async def export_serverless_cache_snapshot(
        self,
        body: ActionExportServerlessCacheSnapshotRequest | ActionExportServerlessCacheSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportServerlessCacheSnapshotErrorBody]:
        """Provides the functionality to export the serverless cache snapshot data to Amazon S3. Available for Valkey
        and Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExportServerlessCacheSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionExportServerlessCacheSnapshotRequest | ActionExportServerlessCacheSnapshotRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_serverless_cache_snapshot_error_mapper,
            request_options=request_options,
        )
