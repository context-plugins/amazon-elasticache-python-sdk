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
from ..errors.add_tags_to_resource_error import AddTagsToResourceErrorBody, add_tags_to_resource_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.remove_tags_from_resource_error import (
    RemoveTagsFromResourceErrorBody,
    remove_tags_from_resource_error_mapper,
)
from ..models.action_add_tags_to_resource_request import (
    ActionAddTagsToResourceRequest,
    ActionAddTagsToResourceRequestDict,
)
from ..models.action_list_tags_for_resource_request import (
    ActionListTagsForResourceRequest,
    ActionListTagsForResourceRequestDict,
)
from ..models.action_remove_tags_from_resource_request import (
    ActionRemoveTagsFromResourceRequest,
    ActionRemoveTagsFromResourceRequestDict,
)
from ..server.server import Server


class TagApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagApiWithRawResponse(client, server, auth)

    def add_tags_to_resource(
        self,
        body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """A tag is a key-value pair where the key and value are case-sensitive. You can use tags to categorize and
        track all your ElastiCache resources. When you add or remove tags on replication groups, those actions will be
        replicated to all nodes in the replication group. For more information, see Resource-level permissions. For
        example, you can use cost-allocation tags to your ElastiCache resources, Amazon generates a cost allocation
        report as a comma-separated value (CSV) file with your usage and costs aggregated by your tags. You can apply
        tags that represent business categories (such as cost centers, application names, or owners) to organize your
        costs across multiple services. For more information, see Using Cost Allocation Tags in Amazon ElastiCache in
        the ElastiCache User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault;
                GlobalReplicationGroupNotFoundFault; ReplicationGroupNotFoundFault; ReservedCacheNodeNotFoundFault;
                ServerlessCacheNotFoundFault; ServerlessCacheSnapshotNotFoundFault; SnapshotNotFoundFault;
                UserGroupNotFoundFault; UserNotFoundFault CacheSubnetGroupNotFoundFault; InvalidARNFault;
                InvalidParameterValueException; InvalidReplicationGroupStateFault;
                InvalidServerlessCacheSnapshotStateFault; InvalidServerlessCacheStateFault; TagQuotaPerResourceExceeded
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_tags_to_resource(body, request_options=request_options))

    def list_tags_for_resource(
        self,
        body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all tags currently on a named resource. A tag is a key-value pair where the key and value are
        case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When you add or remove
        tags on replication groups, those actions will be replicated to all nodes in the replication group. For more
        information, see Resource-level permissions. If the cluster is not in the available state, ListTagsForResource
        returns an error.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault;
                GlobalReplicationGroupNotFoundFault; ReplicationGroupNotFoundFault; ReservedCacheNodeNotFoundFault;
                ServerlessCacheNotFoundFault; ServerlessCacheSnapshotNotFoundFault; SnapshotNotFoundFault;
                UserGroupNotFoundFault; UserNotFoundFault CacheSubnetGroupNotFoundFault; InvalidARNFault;
                InvalidParameterValueException; InvalidReplicationGroupStateFault;
                InvalidServerlessCacheSnapshotStateFault; InvalidServerlessCacheStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(body, request_options=request_options))

    def remove_tags_from_resource(
        self,
        body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the tags identified by the TagKeys list from the named resource. A tag is a key-value pair where the
        key and value are case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When
        you add or remove tags on replication groups, those actions will be replicated to all nodes in the replication
        group. For more information, see Resource-level permissions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault;
                GlobalReplicationGroupNotFoundFault; ReplicationGroupNotFoundFault; ReservedCacheNodeNotFoundFault;
                ServerlessCacheNotFoundFault; ServerlessCacheSnapshotNotFoundFault; SnapshotNotFoundFault;
                TagNotFoundFault; UserGroupNotFoundFault; UserNotFoundFault CacheSubnetGroupNotFoundFault;
                InvalidARNFault; InvalidParameterValueException; InvalidReplicationGroupStateFault;
                InvalidServerlessCacheSnapshotStateFault; InvalidServerlessCacheStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_tags_from_resource(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TagApiWithRawResponse:
        return self._with_raw_response


class AsyncTagApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagApiWithRawResponse(client, server, auth)

    async def add_tags_to_resource(
        self,
        body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """A tag is a key-value pair where the key and value are case-sensitive. You can use tags to categorize and
        track all your ElastiCache resources. When you add or remove tags on replication groups, those actions will be
        replicated to all nodes in the replication group. For more information, see Resource-level permissions. For
        example, you can use cost-allocation tags to your ElastiCache resources, Amazon generates a cost allocation
        report as a comma-separated value (CSV) file with your usage and costs aggregated by your tags. You can apply
        tags that represent business categories (such as cost centers, application names, or owners) to organize your
        costs across multiple services. For more information, see Using Cost Allocation Tags in Amazon ElastiCache in
        the ElastiCache User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault;
                GlobalReplicationGroupNotFoundFault; ReplicationGroupNotFoundFault; ReservedCacheNodeNotFoundFault;
                ServerlessCacheNotFoundFault; ServerlessCacheSnapshotNotFoundFault; SnapshotNotFoundFault;
                UserGroupNotFoundFault; UserNotFoundFault CacheSubnetGroupNotFoundFault; InvalidARNFault;
                InvalidParameterValueException; InvalidReplicationGroupStateFault;
                InvalidServerlessCacheSnapshotStateFault; InvalidServerlessCacheStateFault; TagQuotaPerResourceExceeded
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_tags_to_resource(body, request_options=request_options))

    async def list_tags_for_resource(
        self,
        body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all tags currently on a named resource. A tag is a key-value pair where the key and value are
        case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When you add or remove
        tags on replication groups, those actions will be replicated to all nodes in the replication group. For more
        information, see Resource-level permissions. If the cluster is not in the available state, ListTagsForResource
        returns an error.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault;
                GlobalReplicationGroupNotFoundFault; ReplicationGroupNotFoundFault; ReservedCacheNodeNotFoundFault;
                ServerlessCacheNotFoundFault; ServerlessCacheSnapshotNotFoundFault; SnapshotNotFoundFault;
                UserGroupNotFoundFault; UserNotFoundFault CacheSubnetGroupNotFoundFault; InvalidARNFault;
                InvalidParameterValueException; InvalidReplicationGroupStateFault;
                InvalidServerlessCacheSnapshotStateFault; InvalidServerlessCacheStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_tags_for_resource(body, request_options=request_options))

    async def remove_tags_from_resource(
        self,
        body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the tags identified by the TagKeys list from the named resource. A tag is a key-value pair where the
        key and value are case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When
        you add or remove tags on replication groups, those actions will be replicated to all nodes in the replication
        group. For more information, see Resource-level permissions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault;
                GlobalReplicationGroupNotFoundFault; ReplicationGroupNotFoundFault; ReservedCacheNodeNotFoundFault;
                ServerlessCacheNotFoundFault; ServerlessCacheSnapshotNotFoundFault; SnapshotNotFoundFault;
                TagNotFoundFault; UserGroupNotFoundFault; UserNotFoundFault CacheSubnetGroupNotFoundFault;
                InvalidARNFault; InvalidParameterValueException; InvalidReplicationGroupStateFault;
                InvalidServerlessCacheSnapshotStateFault; InvalidServerlessCacheStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.remove_tags_from_resource(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTagApiWithRawResponse:
        return self._with_raw_response


class TagApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_tags_to_resource(
        self,
        body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsToResourceErrorBody]:
        """A tag is a key-value pair where the key and value are case-sensitive. You can use tags to categorize and
        track all your ElastiCache resources. When you add or remove tags on replication groups, those actions will be
        replicated to all nodes in the replication group. For more information, see Resource-level permissions. For
        example, you can use cost-allocation tags to your ElastiCache resources, Amazon generates a cost allocation
        report as a comma-separated value (CSV) file with your usage and costs aggregated by your tags. You can apply
        tags that represent business categories (such as cost centers, application names, or owners) to organize your
        costs across multiple services. For more information, see Using Cost Allocation Tags in Amazon ElastiCache in
        the ElastiCache User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddTagsToResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_tags_to_resource_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self,
        body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists all tags currently on a named resource. A tag is a key-value pair where the key and value are
        case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When you add or remove
        tags on replication groups, those actions will be replicated to all nodes in the replication group. For more
        information, see Resource-level permissions. If the cluster is not in the available state, ListTagsForResource
        returns an error.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListTagsForResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def remove_tags_from_resource(
        self,
        body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromResourceErrorBody]:
        """Removes the tags identified by the TagKeys list from the named resource. A tag is a key-value pair where the
        key and value are case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When
        you add or remove tags on replication groups, those actions will be replicated to all nodes in the replication
        group. For more information, see Resource-level permissions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveTagsFromResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_tags_from_resource_error_mapper,
            request_options=request_options,
        )


class AsyncTagApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_tags_to_resource(
        self,
        body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsToResourceErrorBody]:
        """A tag is a key-value pair where the key and value are case-sensitive. You can use tags to categorize and
        track all your ElastiCache resources. When you add or remove tags on replication groups, those actions will be
        replicated to all nodes in the replication group. For more information, see Resource-level permissions. For
        example, you can use cost-allocation tags to your ElastiCache resources, Amazon generates a cost allocation
        report as a comma-separated value (CSV) file with your usage and costs aggregated by your tags. You can apply
        tags that represent business categories (such as cost centers, application names, or owners) to organize your
        costs across multiple services. For more information, see Using Cost Allocation Tags in Amazon ElastiCache in
        the ElastiCache User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddTagsToResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_tags_to_resource_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists all tags currently on a named resource. A tag is a key-value pair where the key and value are
        case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When you add or remove
        tags on replication groups, those actions will be replicated to all nodes in the replication group. For more
        information, see Resource-level permissions. If the cluster is not in the available state, ListTagsForResource
        returns an error.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListTagsForResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def remove_tags_from_resource(
        self,
        body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromResourceErrorBody]:
        """Removes the tags identified by the TagKeys list from the named resource. A tag is a key-value pair where the
        key and value are case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When
        you add or remove tags on replication groups, those actions will be replicated to all nodes in the replication
        group. For more information, see Resource-level permissions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveTagsFromResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_tags_from_resource_error_mapper,
            request_options=request_options,
        )
