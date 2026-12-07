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
from ..errors.start_migration_error import StartMigrationErrorBody, start_migration_error_mapper
from ..errors.stop_migration_error import StopMigrationErrorBody, stop_migration_error_mapper
from ..errors.test_migration_error import TestMigrationErrorBody, test_migration_error_mapper
from ..models.action_start_migration_request import ActionStartMigrationRequest, ActionStartMigrationRequestDict
from ..models.action_stop_migration_request import ActionStopMigrationRequest, ActionStopMigrationRequestDict
from ..models.action_test_migration_request import ActionTestMigrationRequest, ActionTestMigrationRequestDict
from ..server.server import Server


class Migration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MigrationWithRawResponse(client, server, auth)

    def start_migration(
        self,
        body: ActionStartMigrationRequest | ActionStartMigrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the migration of data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCacheClusterStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; InvalidReplicationGroupStateFault; InvalidServerlessCacheStateFault;
                MigrationHealthFault; ReplicationGroupAlreadyUnderMigrationFault; ServerlessCacheNotUnderMigrationFault
                ReplicationGroupNotFoundFault; ServerlessCacheNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_migration(body, request_options=request_options))

    def stop_migration(
        self,
        body: ActionStopMigrationRequest | ActionStopMigrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Stops an ongoing data sync between the source and the serverless cache. The migration remains open and the
        data sync can be restarted. This operation is valid only while the migration is syncing; during cutover it
        returns InvalidServerlessCacheStateFault.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidServerlessCacheStateFault;
                ServerlessCacheNotUnderMigrationFault ServerlessCacheNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_migration(body, request_options=request_options))

    def test_migration(
        self,
        body: ActionTestMigrationRequest | ActionTestMigrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Async API to test connection between source and target replication group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCacheClusterStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; InvalidReplicationGroupStateFault;
                ReplicationGroupAlreadyUnderMigrationFault ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.test_migration(body, request_options=request_options))

    @property
    def with_raw_response(self) -> MigrationWithRawResponse:
        return self._with_raw_response


class AsyncMigration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMigrationWithRawResponse(client, server, auth)

    async def start_migration(
        self,
        body: ActionStartMigrationRequest | ActionStartMigrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the migration of data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCacheClusterStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; InvalidReplicationGroupStateFault; InvalidServerlessCacheStateFault;
                MigrationHealthFault; ReplicationGroupAlreadyUnderMigrationFault; ServerlessCacheNotUnderMigrationFault
                ReplicationGroupNotFoundFault; ServerlessCacheNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_migration(body, request_options=request_options))

    async def stop_migration(
        self,
        body: ActionStopMigrationRequest | ActionStopMigrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops an ongoing data sync between the source and the serverless cache. The migration remains open and the
        data sync can be restarted. This operation is valid only while the migration is syncing; during cutover it
        returns InvalidServerlessCacheStateFault.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidServerlessCacheStateFault;
                ServerlessCacheNotUnderMigrationFault ServerlessCacheNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.stop_migration(body, request_options=request_options))

    async def test_migration(
        self,
        body: ActionTestMigrationRequest | ActionTestMigrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Async API to test connection between source and target replication group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCacheClusterStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; InvalidReplicationGroupStateFault;
                ReplicationGroupAlreadyUnderMigrationFault ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.test_migration(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMigrationWithRawResponse:
        return self._with_raw_response


class MigrationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def start_migration(
        self,
        body: ActionStartMigrationRequest | ActionStartMigrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMigrationErrorBody]:
        """Starts the migration of data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartMigration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStartMigrationRequest | ActionStartMigrationRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_migration_error_mapper,
            request_options=request_options,
        )

    def stop_migration(
        self,
        body: ActionStopMigrationRequest | ActionStopMigrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopMigrationErrorBody]:
        """Stops an ongoing data sync between the source and the serverless cache. The migration remains open and the
        data sync can be restarted. This operation is valid only while the migration is syncing; during cutover it
        returns InvalidServerlessCacheStateFault.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StopMigration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStopMigrationRequest | ActionStopMigrationRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_migration_error_mapper,
            request_options=request_options,
        )

    def test_migration(
        self,
        body: ActionTestMigrationRequest | ActionTestMigrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TestMigrationErrorBody]:
        """Async API to test connection between source and target replication group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TestMigration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTestMigrationRequest | ActionTestMigrationRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=test_migration_error_mapper,
            request_options=request_options,
        )


class AsyncMigrationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def start_migration(
        self,
        body: ActionStartMigrationRequest | ActionStartMigrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMigrationErrorBody]:
        """Starts the migration of data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartMigration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStartMigrationRequest | ActionStartMigrationRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_migration_error_mapper,
            request_options=request_options,
        )

    async def stop_migration(
        self,
        body: ActionStopMigrationRequest | ActionStopMigrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopMigrationErrorBody]:
        """Stops an ongoing data sync between the source and the serverless cache. The migration remains open and the
        data sync can be restarted. This operation is valid only while the migration is syncing; during cutover it
        returns InvalidServerlessCacheStateFault.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StopMigration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStopMigrationRequest | ActionStopMigrationRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_migration_error_mapper,
            request_options=request_options,
        )

    async def test_migration(
        self,
        body: ActionTestMigrationRequest | ActionTestMigrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TestMigrationErrorBody]:
        """Async API to test connection between source and target replication group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TestMigration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTestMigrationRequest | ActionTestMigrationRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=test_migration_error_mapper,
            request_options=request_options,
        )
