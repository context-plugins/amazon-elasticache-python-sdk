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
from ..errors.create_global_replication_group_error import (
    CreateGlobalReplicationGroupErrorBody,
    create_global_replication_group_error_mapper,
)
from ..errors.delete_global_replication_group_error import (
    DeleteGlobalReplicationGroupErrorBody,
    delete_global_replication_group_error_mapper,
)
from ..errors.describe_global_replication_groups_error import (
    DescribeGlobalReplicationGroupsErrorBody,
    describe_global_replication_groups_error_mapper,
)
from ..errors.disassociate_global_replication_group_error import (
    DisassociateGlobalReplicationGroupErrorBody,
    disassociate_global_replication_group_error_mapper,
)
from ..errors.modify_global_replication_group_error import (
    ModifyGlobalReplicationGroupErrorBody,
    modify_global_replication_group_error_mapper,
)
from ..models.action_create_global_replication_group_request import (
    ActionCreateGlobalReplicationGroupRequest,
    ActionCreateGlobalReplicationGroupRequestDict,
)
from ..models.action_delete_global_replication_group_request import (
    ActionDeleteGlobalReplicationGroupRequest,
    ActionDeleteGlobalReplicationGroupRequestDict,
)
from ..models.action_describe_global_replication_groups_request import (
    ActionDescribeGlobalReplicationGroupsRequest,
    ActionDescribeGlobalReplicationGroupsRequestDict,
)
from ..models.action_disassociate_global_replication_group_request import (
    ActionDisassociateGlobalReplicationGroupRequest,
    ActionDisassociateGlobalReplicationGroupRequestDict,
)
from ..models.action_modify_global_replication_group_request import (
    ActionModifyGlobalReplicationGroupRequest,
    ActionModifyGlobalReplicationGroupRequestDict,
)
from ..server.server import Server


class GlobalReplicationGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GlobalReplicationGroupApiWithRawResponse(client, server, auth)

    def create_global_replication_group(
        self,
        body: ActionCreateGlobalReplicationGroupRequest | ActionCreateGlobalReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Global Datastore offers fully managed, fast, reliable and secure cross-region replication. Using Global
        Datastore with Valkey or Redis OSS, you can create cross-region read replica clusters for ElastiCache to enable
        low-latency reads and disaster recovery across regions. For more information, see Replication Across Regions
        Using Global Datastore. The GlobalReplicationGroupIdSuffix is the name of the Global datastore. The
        PrimaryReplicationGroupId represents the name of the primary cluster that accepts writes and will replicate
        updates to the secondary cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalReplicationGroupAlreadyExistsFault; InvalidParameterValueException;
                InvalidReplicationGroupStateFault; ServiceLinkedRoleNotFoundFault; TagQuotaPerResourceExceeded
                ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_global_replication_group(body, request_options=request_options))

    def delete_global_replication_group(
        self,
        body: ActionDeleteGlobalReplicationGroupRequest | ActionDeleteGlobalReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deleting a Global datastore is a two-step process: First, you must DisassociateGlobalReplicationGroup to
        remove the secondary clusters in the Global datastore. Once the Global datastore contains only the primary
        cluster, you can use the DeleteGlobalReplicationGroup API to delete the Global datastore while retainining the
        primary cluster using RetainPrimaryReplicationGroup=true. Since the Global Datastore has only a primary cluster,
        you can delete the Global Datastore while retaining the primary by setting RetainPrimaryReplicationGroup=true.
        The primary cluster is never deleted when deleting a Global Datastore. It can only be deleted when it no longer
        is associated with any Global Datastore. When you receive a successful response from this operation, Amazon
        ElastiCache immediately begins deleting the selected resources; you cannot cancel or revert this operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalReplicationGroupNotFoundFault InvalidGlobalReplicationGroupStateFault;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_global_replication_group(body, request_options=request_options))

    def describe_global_replication_groups(
        self,
        body: ActionDescribeGlobalReplicationGroupsRequest | ActionDescribeGlobalReplicationGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a particular global replication group. If no identifier is specified, returns
        information about all Global datastores.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalReplicationGroupNotFoundFault InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_global_replication_groups(body, request_options=request_options))

    def disassociate_global_replication_group(
        self,
        body: ActionDisassociateGlobalReplicationGroupRequest | ActionDisassociateGlobalReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Remove a secondary cluster from the Global datastore using the Global datastore name. The secondary cluster
        will no longer receive updates from the primary cluster, but will remain as a standalone cluster in that Amazon
        region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalReplicationGroupNotFoundFault InvalidGlobalReplicationGroupStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_global_replication_group(body, request_options=request_options)
        )

    def modify_global_replication_group(
        self,
        body: ActionModifyGlobalReplicationGroupRequest | ActionModifyGlobalReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the settings for a Global datastore.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalReplicationGroupNotFoundFault InvalidGlobalReplicationGroupStateFault;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_global_replication_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> GlobalReplicationGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncGlobalReplicationGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGlobalReplicationGroupApiWithRawResponse(client, server, auth)

    async def create_global_replication_group(
        self,
        body: ActionCreateGlobalReplicationGroupRequest | ActionCreateGlobalReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Global Datastore offers fully managed, fast, reliable and secure cross-region replication. Using Global
        Datastore with Valkey or Redis OSS, you can create cross-region read replica clusters for ElastiCache to enable
        low-latency reads and disaster recovery across regions. For more information, see Replication Across Regions
        Using Global Datastore. The GlobalReplicationGroupIdSuffix is the name of the Global datastore. The
        PrimaryReplicationGroupId represents the name of the primary cluster that accepts writes and will replicate
        updates to the secondary cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalReplicationGroupAlreadyExistsFault; InvalidParameterValueException;
                InvalidReplicationGroupStateFault; ServiceLinkedRoleNotFoundFault; TagQuotaPerResourceExceeded
                ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_global_replication_group(body, request_options=request_options)
        )

    async def delete_global_replication_group(
        self,
        body: ActionDeleteGlobalReplicationGroupRequest | ActionDeleteGlobalReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deleting a Global datastore is a two-step process: First, you must DisassociateGlobalReplicationGroup to
        remove the secondary clusters in the Global datastore. Once the Global datastore contains only the primary
        cluster, you can use the DeleteGlobalReplicationGroup API to delete the Global datastore while retainining the
        primary cluster using RetainPrimaryReplicationGroup=true. Since the Global Datastore has only a primary cluster,
        you can delete the Global Datastore while retaining the primary by setting RetainPrimaryReplicationGroup=true.
        The primary cluster is never deleted when deleting a Global Datastore. It can only be deleted when it no longer
        is associated with any Global Datastore. When you receive a successful response from this operation, Amazon
        ElastiCache immediately begins deleting the selected resources; you cannot cancel or revert this operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalReplicationGroupNotFoundFault InvalidGlobalReplicationGroupStateFault;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_global_replication_group(body, request_options=request_options)
        )

    async def describe_global_replication_groups(
        self,
        body: ActionDescribeGlobalReplicationGroupsRequest | ActionDescribeGlobalReplicationGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a particular global replication group. If no identifier is specified, returns
        information about all Global datastores.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalReplicationGroupNotFoundFault InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_global_replication_groups(body, request_options=request_options)
        )

    async def disassociate_global_replication_group(
        self,
        body: ActionDisassociateGlobalReplicationGroupRequest | ActionDisassociateGlobalReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Remove a secondary cluster from the Global datastore using the Global datastore name. The secondary cluster
        will no longer receive updates from the primary cluster, but will remain as a standalone cluster in that Amazon
        region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalReplicationGroupNotFoundFault InvalidGlobalReplicationGroupStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_global_replication_group(body, request_options=request_options)
        )

    async def modify_global_replication_group(
        self,
        body: ActionModifyGlobalReplicationGroupRequest | ActionModifyGlobalReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the settings for a Global datastore.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalReplicationGroupNotFoundFault InvalidGlobalReplicationGroupStateFault;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_global_replication_group(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGlobalReplicationGroupApiWithRawResponse:
        return self._with_raw_response


class GlobalReplicationGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_global_replication_group(
        self,
        body: ActionCreateGlobalReplicationGroupRequest | ActionCreateGlobalReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGlobalReplicationGroupErrorBody]:
        """Global Datastore offers fully managed, fast, reliable and secure cross-region replication. Using Global
        Datastore with Valkey or Redis OSS, you can create cross-region read replica clusters for ElastiCache to enable
        low-latency reads and disaster recovery across regions. For more information, see Replication Across Regions
        Using Global Datastore. The GlobalReplicationGroupIdSuffix is the name of the Global datastore. The
        PrimaryReplicationGroupId represents the name of the primary cluster that accepts writes and will replicate
        updates to the secondary cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateGlobalReplicationGroupRequest | ActionCreateGlobalReplicationGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_global_replication_group_error_mapper,
            request_options=request_options,
        )

    def delete_global_replication_group(
        self,
        body: ActionDeleteGlobalReplicationGroupRequest | ActionDeleteGlobalReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteGlobalReplicationGroupErrorBody]:
        """Deleting a Global datastore is a two-step process: First, you must DisassociateGlobalReplicationGroup to
        remove the secondary clusters in the Global datastore. Once the Global datastore contains only the primary
        cluster, you can use the DeleteGlobalReplicationGroup API to delete the Global datastore while retainining the
        primary cluster using RetainPrimaryReplicationGroup=true. Since the Global Datastore has only a primary cluster,
        you can delete the Global Datastore while retaining the primary by setting RetainPrimaryReplicationGroup=true.
        The primary cluster is never deleted when deleting a Global Datastore. It can only be deleted when it no longer
        is associated with any Global Datastore. When you receive a successful response from this operation, Amazon
        ElastiCache immediately begins deleting the selected resources; you cannot cancel or revert this operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteGlobalReplicationGroupRequest | ActionDeleteGlobalReplicationGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_global_replication_group_error_mapper,
            request_options=request_options,
        )

    def describe_global_replication_groups(
        self,
        body: ActionDescribeGlobalReplicationGroupsRequest | ActionDescribeGlobalReplicationGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGlobalReplicationGroupsErrorBody]:
        """Returns information about a particular global replication group. If no identifier is specified, returns
        information about all Global datastores.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeGlobalReplicationGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeGlobalReplicationGroupsRequest | ActionDescribeGlobalReplicationGroupsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_global_replication_groups_error_mapper,
            request_options=request_options,
        )

    def disassociate_global_replication_group(
        self,
        body: ActionDisassociateGlobalReplicationGroupRequest | ActionDisassociateGlobalReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateGlobalReplicationGroupErrorBody]:
        """Remove a secondary cluster from the Global datastore using the Global datastore name. The secondary cluster
        will no longer receive updates from the primary cluster, but will remain as a standalone cluster in that Amazon
        region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisassociateGlobalReplicationGroupRequest
                        | ActionDisassociateGlobalReplicationGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_global_replication_group_error_mapper,
            request_options=request_options,
        )

    def modify_global_replication_group(
        self,
        body: ActionModifyGlobalReplicationGroupRequest | ActionModifyGlobalReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyGlobalReplicationGroupErrorBody]:
        """Modifies the settings for a Global datastore.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyGlobalReplicationGroupRequest | ActionModifyGlobalReplicationGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_global_replication_group_error_mapper,
            request_options=request_options,
        )


class AsyncGlobalReplicationGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_global_replication_group(
        self,
        body: ActionCreateGlobalReplicationGroupRequest | ActionCreateGlobalReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGlobalReplicationGroupErrorBody]:
        """Global Datastore offers fully managed, fast, reliable and secure cross-region replication. Using Global
        Datastore with Valkey or Redis OSS, you can create cross-region read replica clusters for ElastiCache to enable
        low-latency reads and disaster recovery across regions. For more information, see Replication Across Regions
        Using Global Datastore. The GlobalReplicationGroupIdSuffix is the name of the Global datastore. The
        PrimaryReplicationGroupId represents the name of the primary cluster that accepts writes and will replicate
        updates to the secondary cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateGlobalReplicationGroupRequest | ActionCreateGlobalReplicationGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_global_replication_group_error_mapper,
            request_options=request_options,
        )

    async def delete_global_replication_group(
        self,
        body: ActionDeleteGlobalReplicationGroupRequest | ActionDeleteGlobalReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteGlobalReplicationGroupErrorBody]:
        """Deleting a Global datastore is a two-step process: First, you must DisassociateGlobalReplicationGroup to
        remove the secondary clusters in the Global datastore. Once the Global datastore contains only the primary
        cluster, you can use the DeleteGlobalReplicationGroup API to delete the Global datastore while retainining the
        primary cluster using RetainPrimaryReplicationGroup=true. Since the Global Datastore has only a primary cluster,
        you can delete the Global Datastore while retaining the primary by setting RetainPrimaryReplicationGroup=true.
        The primary cluster is never deleted when deleting a Global Datastore. It can only be deleted when it no longer
        is associated with any Global Datastore. When you receive a successful response from this operation, Amazon
        ElastiCache immediately begins deleting the selected resources; you cannot cancel or revert this operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteGlobalReplicationGroupRequest | ActionDeleteGlobalReplicationGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_global_replication_group_error_mapper,
            request_options=request_options,
        )

    async def describe_global_replication_groups(
        self,
        body: ActionDescribeGlobalReplicationGroupsRequest | ActionDescribeGlobalReplicationGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGlobalReplicationGroupsErrorBody]:
        """Returns information about a particular global replication group. If no identifier is specified, returns
        information about all Global datastores.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeGlobalReplicationGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeGlobalReplicationGroupsRequest | ActionDescribeGlobalReplicationGroupsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_global_replication_groups_error_mapper,
            request_options=request_options,
        )

    async def disassociate_global_replication_group(
        self,
        body: ActionDisassociateGlobalReplicationGroupRequest | ActionDisassociateGlobalReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateGlobalReplicationGroupErrorBody]:
        """Remove a secondary cluster from the Global datastore using the Global datastore name. The secondary cluster
        will no longer receive updates from the primary cluster, but will remain as a standalone cluster in that Amazon
        region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisassociateGlobalReplicationGroupRequest
                        | ActionDisassociateGlobalReplicationGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_global_replication_group_error_mapper,
            request_options=request_options,
        )

    async def modify_global_replication_group(
        self,
        body: ActionModifyGlobalReplicationGroupRequest | ActionModifyGlobalReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyGlobalReplicationGroupErrorBody]:
        """Modifies the settings for a Global datastore.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyGlobalReplicationGroupRequest | ActionModifyGlobalReplicationGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_global_replication_group_error_mapper,
            request_options=request_options,
        )
