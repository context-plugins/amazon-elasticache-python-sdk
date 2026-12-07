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
from ..errors.create_snapshot_error import CreateSnapshotErrorBody, create_snapshot_error_mapper
from ..errors.delete_snapshot_error import DeleteSnapshotErrorBody, delete_snapshot_error_mapper
from ..errors.describe_snapshots_error import DescribeSnapshotsErrorBody, describe_snapshots_error_mapper
from ..models.action_create_snapshot_request import ActionCreateSnapshotRequest, ActionCreateSnapshotRequestDict
from ..models.action_delete_snapshot_request import ActionDeleteSnapshotRequest, ActionDeleteSnapshotRequestDict
from ..models.action_describe_snapshots_request import (
    ActionDescribeSnapshotsRequest,
    ActionDescribeSnapshotsRequestDict,
)
from ..server.server import Server


class SnapshotApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SnapshotApiWithRawResponse(client, server, auth)

    def create_snapshot(
        self,
        body: ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a copy of an entire cluster or replication group at a specific moment in time. This operation is
        valid for Valkey or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; ReplicationGroupNotFoundFault InvalidCacheClusterStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidReplicationGroupStateFault;
                SnapshotAlreadyExistsFault; SnapshotFeatureNotSupportedFault; SnapshotQuotaExceededFault;
                TagQuotaPerResourceExceeded ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_snapshot(body, request_options=request_options))

    def delete_snapshot(
        self,
        body: ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing snapshot. When you receive a successful response from this operation, ElastiCache
        immediately begins deleting the snapshot; you cannot cancel or revert this operation. This operation is valid
        for Valkey or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException; InvalidSnapshotStateFault
                SnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_snapshot(body, request_options=request_options))

    def describe_snapshots(
        self,
        body: ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about cluster or replication group snapshots. By default, DescribeSnapshots lists all of
        your snapshots; it can optionally describe a single snapshot, or just the snapshots associated with a particular
        cache cluster. This operation is valid for Valkey or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; SnapshotNotFoundFault InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_snapshots(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SnapshotApiWithRawResponse:
        return self._with_raw_response


class AsyncSnapshotApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSnapshotApiWithRawResponse(client, server, auth)

    async def create_snapshot(
        self,
        body: ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a copy of an entire cluster or replication group at a specific moment in time. This operation is
        valid for Valkey or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; ReplicationGroupNotFoundFault InvalidCacheClusterStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidReplicationGroupStateFault;
                SnapshotAlreadyExistsFault; SnapshotFeatureNotSupportedFault; SnapshotQuotaExceededFault;
                TagQuotaPerResourceExceeded ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_snapshot(body, request_options=request_options))

    async def delete_snapshot(
        self,
        body: ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing snapshot. When you receive a successful response from this operation, ElastiCache
        immediately begins deleting the snapshot; you cannot cancel or revert this operation. This operation is valid
        for Valkey or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException; InvalidSnapshotStateFault
                SnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_snapshot(body, request_options=request_options))

    async def describe_snapshots(
        self,
        body: ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about cluster or replication group snapshots. By default, DescribeSnapshots lists all of
        your snapshots; it can optionally describe a single snapshot, or just the snapshots associated with a particular
        cache cluster. This operation is valid for Valkey or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; SnapshotNotFoundFault InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_snapshots(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSnapshotApiWithRawResponse:
        return self._with_raw_response


class SnapshotApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_snapshot(
        self,
        body: ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSnapshotErrorBody]:
        """Creates a copy of an entire cluster or replication group at a specific moment in time. This operation is
        valid for Valkey or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_snapshot_error_mapper,
            request_options=request_options,
        )

    def delete_snapshot(
        self,
        body: ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSnapshotErrorBody]:
        """Deletes an existing snapshot. When you receive a successful response from this operation, ElastiCache
        immediately begins deleting the snapshot; you cannot cancel or revert this operation. This operation is valid
        for Valkey or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_snapshot_error_mapper,
            request_options=request_options,
        )

    def describe_snapshots(
        self,
        body: ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSnapshotsErrorBody]:
        """Returns information about cluster or replication group snapshots. By default, DescribeSnapshots lists all of
        your snapshots; it can optionally describe a single snapshot, or just the snapshots associated with a particular
        cache cluster. This operation is valid for Valkey or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSnapshots"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_snapshots_error_mapper,
            request_options=request_options,
        )


class AsyncSnapshotApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_snapshot(
        self,
        body: ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSnapshotErrorBody]:
        """Creates a copy of an entire cluster or replication group at a specific moment in time. This operation is
        valid for Valkey or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_snapshot_error_mapper,
            request_options=request_options,
        )

    async def delete_snapshot(
        self,
        body: ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSnapshotErrorBody]:
        """Deletes an existing snapshot. When you receive a successful response from this operation, ElastiCache
        immediately begins deleting the snapshot; you cannot cancel or revert this operation. This operation is valid
        for Valkey or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_snapshot_error_mapper,
            request_options=request_options,
        )

    async def describe_snapshots(
        self,
        body: ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSnapshotsErrorBody]:
        """Returns information about cluster or replication group snapshots. By default, DescribeSnapshots lists all of
        your snapshots; it can optionally describe a single snapshot, or just the snapshots associated with a particular
        cache cluster. This operation is valid for Valkey or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSnapshots"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_snapshots_error_mapper,
            request_options=request_options,
        )
