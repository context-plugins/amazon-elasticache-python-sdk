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
from ..errors.create_cache_cluster_error import CreateCacheClusterErrorBody, create_cache_cluster_error_mapper
from ..errors.create_replication_group_error import (
    CreateReplicationGroupErrorBody,
    create_replication_group_error_mapper,
)
from ..errors.delete_cache_cluster_error import DeleteCacheClusterErrorBody, delete_cache_cluster_error_mapper
from ..errors.describe_cache_clusters_error import DescribeCacheClustersErrorBody, describe_cache_clusters_error_mapper
from ..errors.describe_replication_groups_error import (
    DescribeReplicationGroupsErrorBody,
    describe_replication_groups_error_mapper,
)
from ..models.action_create_cache_cluster_request import (
    ActionCreateCacheClusterRequest,
    ActionCreateCacheClusterRequestDict,
)
from ..models.action_create_replication_group_request import (
    ActionCreateReplicationGroupRequest,
    ActionCreateReplicationGroupRequestDict,
)
from ..models.action_delete_cache_cluster_request import (
    ActionDeleteCacheClusterRequest,
    ActionDeleteCacheClusterRequestDict,
)
from ..models.action_describe_cache_clusters_request import (
    ActionDescribeCacheClustersRequest,
    ActionDescribeCacheClustersRequestDict,
)
from ..models.action_describe_replication_groups_request import (
    ActionDescribeReplicationGroupsRequest,
    ActionDescribeReplicationGroupsRequestDict,
)
from ..server.server import Server


class AmazonElasticacheApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AmazonElasticacheApiWithRawResponse(client, server, auth)

    def create_cache_cluster(
        self,
        body: ActionCreateCacheClusterRequest | ActionCreateCacheClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a cluster. All nodes in the cluster run the same protocol-compliant cache engine software, either
        Memcached, Valkey or Redis OSS. This operation is not supported for Valkey or Redis OSS (cluster mode enabled)
        clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterAlreadyExistsFault; CacheSubnetGroupNotFoundFault;
                ClusterQuotaForCustomerExceededFault; InsufficientCacheClusterCapacityFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidReplicationGroupStateFault;
                InvalidVPCNetworkStateFault; NodeQuotaForClusterExceededFault; NodeQuotaForCustomerExceededFault;
                TagQuotaPerResourceExceeded CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault;
                ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_cache_cluster(body, request_options=request_options))

    def create_replication_group(
        self,
        body: ActionCreateReplicationGroupRequest | ActionCreateReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Valkey or Redis OSS (cluster mode disabled) or a Valkey or Redis OSS (cluster mode enabled)
        replication group. This API can be used to create a standalone regional replication group or a secondary
        replication group associated with a Global datastore. A Valkey or Redis OSS (cluster mode disabled) replication
        group is a collection of nodes, where one of the nodes is a read/write primary and the others are read-only
        replicas. Writes to the primary are asynchronously propagated to the replicas. A Valkey or Redis OSS
        cluster-mode enabled cluster is comprised of from 1 to 90 shards (API/CLI: node groups). Each shard has a
        primary node and up to 5 read-only replica nodes. The configuration can range from 90 shards and 0 replicas to
        15 shards and 5 replicas, which is the maximum number or replicas allowed. The node or shard limit can be
        increased to a maximum of 500 per cluster if the Valkey or Redis OSS engine version is 5.0.6 or higher. For
        example, you can choose to configure a 500 node cluster that ranges between 83 shards (one primary and 5
        replicas per shard) and 500 shards (single primary and no replicas). Make sure there are enough available IP
        addresses to accommodate th

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault;
                GlobalReplicationGroupNotFoundFault; UserGroupNotFoundFault CacheSubnetGroupNotFoundFault;
                ClusterQuotaForCustomerExceededFault; InsufficientCacheClusterCapacityFault;
                InvalidCacheClusterStateFault; InvalidGlobalReplicationGroupStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidUserGroupStateFault;
                InvalidVPCNetworkStateFault; NodeGroupsPerReplicationGroupQuotaExceededFault;
                NodeQuotaForClusterExceededFault; NodeQuotaForCustomerExceededFault; ReplicationGroupAlreadyExistsFault;
                TagQuotaPerResourceExceeded ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_replication_group(body, request_options=request_options))

    def delete_cache_cluster(
        self,
        body: ActionDeleteCacheClusterRequest | ActionDeleteCacheClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a previously provisioned cluster. DeleteCacheCluster deletes all associated cache nodes, node
        endpoints and the cluster itself. When you receive a successful response from this operation, Amazon ElastiCache
        immediately begins deleting the cluster; you cannot cancel or revert this operation. This operation is not valid
        for: Valkey or Redis OSS (cluster mode enabled) clusters Valkey or Redis OSS (cluster mode disabled) clusters A
        cluster that is the last read replica of a replication group A cluster that is the primary node of a replication
        group A node group (shard) that has Multi-AZ mode enabled A cluster from a Valkey or Redis OSS (cluster mode
        enabled) replication group A cluster that is not in the available state

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault InvalidCacheClusterStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; SnapshotAlreadyExistsFault; SnapshotFeatureNotSupportedFault;
                SnapshotQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_cache_cluster(body, request_options=request_options))

    def describe_cache_clusters(
        self,
        body: ActionDescribeCacheClustersRequest | ActionDescribeCacheClustersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about all provisioned clusters if no cluster identifier is specified, or about a specific
        cache cluster if a cluster identifier is supplied. By default, abbreviated information about the clusters is
        returned. You can use the optional ShowCacheNodeInfo flag to retrieve detailed information about the cache nodes
        associated with the clusters. These details include the DNS address and port for the cache node endpoint. If the
        cluster is in the creating state, only cluster-level information is displayed until all of the nodes are
        successfully provisioned. If the cluster is in the deleting state, only cluster-level information is displayed.
        If cache nodes are currently being added to the cluster, node endpoint information and creation time for the
        additional nodes are not displayed until they are completely provisioned. When the cluster state is available,
        the cluster is ready for use. If cache nodes are currently being removed from the cluster, no endpoint
        information for the removed nodes is displayed.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault InvalidParameterCombinationException; InvalidParameterValueException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_cache_clusters(body, request_options=request_options))

    def describe_replication_groups(
        self,
        body: ActionDescribeReplicationGroupsRequest | ActionDescribeReplicationGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a particular replication group. If no identifier is specified,
        DescribeReplicationGroups returns information about all replication groups. This operation is valid for Valkey
        or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ReplicationGroupNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_replication_groups(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AmazonElasticacheApiWithRawResponse:
        return self._with_raw_response


class AsyncAmazonElasticacheApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAmazonElasticacheApiWithRawResponse(client, server, auth)

    async def create_cache_cluster(
        self,
        body: ActionCreateCacheClusterRequest | ActionCreateCacheClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a cluster. All nodes in the cluster run the same protocol-compliant cache engine software, either
        Memcached, Valkey or Redis OSS. This operation is not supported for Valkey or Redis OSS (cluster mode enabled)
        clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterAlreadyExistsFault; CacheSubnetGroupNotFoundFault;
                ClusterQuotaForCustomerExceededFault; InsufficientCacheClusterCapacityFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidReplicationGroupStateFault;
                InvalidVPCNetworkStateFault; NodeQuotaForClusterExceededFault; NodeQuotaForCustomerExceededFault;
                TagQuotaPerResourceExceeded CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault;
                ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_cache_cluster(body, request_options=request_options))

    async def create_replication_group(
        self,
        body: ActionCreateReplicationGroupRequest | ActionCreateReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Valkey or Redis OSS (cluster mode disabled) or a Valkey or Redis OSS (cluster mode enabled)
        replication group. This API can be used to create a standalone regional replication group or a secondary
        replication group associated with a Global datastore. A Valkey or Redis OSS (cluster mode disabled) replication
        group is a collection of nodes, where one of the nodes is a read/write primary and the others are read-only
        replicas. Writes to the primary are asynchronously propagated to the replicas. A Valkey or Redis OSS
        cluster-mode enabled cluster is comprised of from 1 to 90 shards (API/CLI: node groups). Each shard has a
        primary node and up to 5 read-only replica nodes. The configuration can range from 90 shards and 0 replicas to
        15 shards and 5 replicas, which is the maximum number or replicas allowed. The node or shard limit can be
        increased to a maximum of 500 per cluster if the Valkey or Redis OSS engine version is 5.0.6 or higher. For
        example, you can choose to configure a 500 node cluster that ranges between 83 shards (one primary and 5
        replicas per shard) and 500 shards (single primary and no replicas). Make sure there are enough available IP
        addresses to accommodate th

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault;
                GlobalReplicationGroupNotFoundFault; UserGroupNotFoundFault CacheSubnetGroupNotFoundFault;
                ClusterQuotaForCustomerExceededFault; InsufficientCacheClusterCapacityFault;
                InvalidCacheClusterStateFault; InvalidGlobalReplicationGroupStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidUserGroupStateFault;
                InvalidVPCNetworkStateFault; NodeGroupsPerReplicationGroupQuotaExceededFault;
                NodeQuotaForClusterExceededFault; NodeQuotaForCustomerExceededFault; ReplicationGroupAlreadyExistsFault;
                TagQuotaPerResourceExceeded ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_replication_group(body, request_options=request_options))

    async def delete_cache_cluster(
        self,
        body: ActionDeleteCacheClusterRequest | ActionDeleteCacheClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a previously provisioned cluster. DeleteCacheCluster deletes all associated cache nodes, node
        endpoints and the cluster itself. When you receive a successful response from this operation, Amazon ElastiCache
        immediately begins deleting the cluster; you cannot cancel or revert this operation. This operation is not valid
        for: Valkey or Redis OSS (cluster mode enabled) clusters Valkey or Redis OSS (cluster mode disabled) clusters A
        cluster that is the last read replica of a replication group A cluster that is the primary node of a replication
        group A node group (shard) that has Multi-AZ mode enabled A cluster from a Valkey or Redis OSS (cluster mode
        enabled) replication group A cluster that is not in the available state

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault InvalidCacheClusterStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; SnapshotAlreadyExistsFault; SnapshotFeatureNotSupportedFault;
                SnapshotQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_cache_cluster(body, request_options=request_options))

    async def describe_cache_clusters(
        self,
        body: ActionDescribeCacheClustersRequest | ActionDescribeCacheClustersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about all provisioned clusters if no cluster identifier is specified, or about a specific
        cache cluster if a cluster identifier is supplied. By default, abbreviated information about the clusters is
        returned. You can use the optional ShowCacheNodeInfo flag to retrieve detailed information about the cache nodes
        associated with the clusters. These details include the DNS address and port for the cache node endpoint. If the
        cluster is in the creating state, only cluster-level information is displayed until all of the nodes are
        successfully provisioned. If the cluster is in the deleting state, only cluster-level information is displayed.
        If cache nodes are currently being added to the cluster, node endpoint information and creation time for the
        additional nodes are not displayed until they are completely provisioned. When the cluster state is available,
        the cluster is ready for use. If cache nodes are currently being removed from the cluster, no endpoint
        information for the removed nodes is displayed.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault InvalidParameterCombinationException; InvalidParameterValueException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_cache_clusters(body, request_options=request_options))

    async def describe_replication_groups(
        self,
        body: ActionDescribeReplicationGroupsRequest | ActionDescribeReplicationGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a particular replication group. If no identifier is specified,
        DescribeReplicationGroups returns information about all replication groups. This operation is valid for Valkey
        or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ReplicationGroupNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_replication_groups(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAmazonElasticacheApiWithRawResponse:
        return self._with_raw_response


class AmazonElasticacheApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cache_cluster(
        self,
        body: ActionCreateCacheClusterRequest | ActionCreateCacheClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCacheClusterErrorBody]:
        """Creates a cluster. All nodes in the cluster run the same protocol-compliant cache engine software, either
        Memcached, Valkey or Redis OSS. This operation is not supported for Valkey or Redis OSS (cluster mode enabled)
        clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCacheCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateCacheClusterRequest | ActionCreateCacheClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_cache_cluster_error_mapper,
            request_options=request_options,
        )

    def create_replication_group(
        self,
        body: ActionCreateReplicationGroupRequest | ActionCreateReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateReplicationGroupErrorBody]:
        """Creates a Valkey or Redis OSS (cluster mode disabled) or a Valkey or Redis OSS (cluster mode enabled)
        replication group. This API can be used to create a standalone regional replication group or a secondary
        replication group associated with a Global datastore. A Valkey or Redis OSS (cluster mode disabled) replication
        group is a collection of nodes, where one of the nodes is a read/write primary and the others are read-only
        replicas. Writes to the primary are asynchronously propagated to the replicas. A Valkey or Redis OSS
        cluster-mode enabled cluster is comprised of from 1 to 90 shards (API/CLI: node groups). Each shard has a
        primary node and up to 5 read-only replica nodes. The configuration can range from 90 shards and 0 replicas to
        15 shards and 5 replicas, which is the maximum number or replicas allowed. The node or shard limit can be
        increased to a maximum of 500 per cluster if the Valkey or Redis OSS engine version is 5.0.6 or higher. For
        example, you can choose to configure a 500 node cluster that ranges between 83 shards (one primary and 5
        replicas per shard) and 500 shards (single primary and no replicas). Make sure there are enough available IP
        addresses to accommodate th

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateReplicationGroupRequest | ActionCreateReplicationGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_replication_group_error_mapper,
            request_options=request_options,
        )

    def delete_cache_cluster(
        self,
        body: ActionDeleteCacheClusterRequest | ActionDeleteCacheClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCacheClusterErrorBody]:
        """Deletes a previously provisioned cluster. DeleteCacheCluster deletes all associated cache nodes, node
        endpoints and the cluster itself. When you receive a successful response from this operation, Amazon ElastiCache
        immediately begins deleting the cluster; you cannot cancel or revert this operation. This operation is not valid
        for: Valkey or Redis OSS (cluster mode enabled) clusters Valkey or Redis OSS (cluster mode disabled) clusters A
        cluster that is the last read replica of a replication group A cluster that is the primary node of a replication
        group A node group (shard) that has Multi-AZ mode enabled A cluster from a Valkey or Redis OSS (cluster mode
        enabled) replication group A cluster that is not in the available state

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCacheCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteCacheClusterRequest | ActionDeleteCacheClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_cache_cluster_error_mapper,
            request_options=request_options,
        )

    def describe_cache_clusters(
        self,
        body: ActionDescribeCacheClustersRequest | ActionDescribeCacheClustersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCacheClustersErrorBody]:
        """Returns information about all provisioned clusters if no cluster identifier is specified, or about a specific
        cache cluster if a cluster identifier is supplied. By default, abbreviated information about the clusters is
        returned. You can use the optional ShowCacheNodeInfo flag to retrieve detailed information about the cache nodes
        associated with the clusters. These details include the DNS address and port for the cache node endpoint. If the
        cluster is in the creating state, only cluster-level information is displayed until all of the nodes are
        successfully provisioned. If the cluster is in the deleting state, only cluster-level information is displayed.
        If cache nodes are currently being added to the cluster, node endpoint information and creation time for the
        additional nodes are not displayed until they are completely provisioned. When the cluster state is available,
        the cluster is ready for use. If cache nodes are currently being removed from the cluster, no endpoint
        information for the removed nodes is displayed.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCacheClusters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCacheClustersRequest | ActionDescribeCacheClustersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_cache_clusters_error_mapper,
            request_options=request_options,
        )

    def describe_replication_groups(
        self,
        body: ActionDescribeReplicationGroupsRequest | ActionDescribeReplicationGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationGroupsErrorBody]:
        """Returns information about a particular replication group. If no identifier is specified,
        DescribeReplicationGroups returns information about all replication groups. This operation is valid for Valkey
        or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeReplicationGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeReplicationGroupsRequest | ActionDescribeReplicationGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_replication_groups_error_mapper,
            request_options=request_options,
        )


class AsyncAmazonElasticacheApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cache_cluster(
        self,
        body: ActionCreateCacheClusterRequest | ActionCreateCacheClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCacheClusterErrorBody]:
        """Creates a cluster. All nodes in the cluster run the same protocol-compliant cache engine software, either
        Memcached, Valkey or Redis OSS. This operation is not supported for Valkey or Redis OSS (cluster mode enabled)
        clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCacheCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateCacheClusterRequest | ActionCreateCacheClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_cache_cluster_error_mapper,
            request_options=request_options,
        )

    async def create_replication_group(
        self,
        body: ActionCreateReplicationGroupRequest | ActionCreateReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateReplicationGroupErrorBody]:
        """Creates a Valkey or Redis OSS (cluster mode disabled) or a Valkey or Redis OSS (cluster mode enabled)
        replication group. This API can be used to create a standalone regional replication group or a secondary
        replication group associated with a Global datastore. A Valkey or Redis OSS (cluster mode disabled) replication
        group is a collection of nodes, where one of the nodes is a read/write primary and the others are read-only
        replicas. Writes to the primary are asynchronously propagated to the replicas. A Valkey or Redis OSS
        cluster-mode enabled cluster is comprised of from 1 to 90 shards (API/CLI: node groups). Each shard has a
        primary node and up to 5 read-only replica nodes. The configuration can range from 90 shards and 0 replicas to
        15 shards and 5 replicas, which is the maximum number or replicas allowed. The node or shard limit can be
        increased to a maximum of 500 per cluster if the Valkey or Redis OSS engine version is 5.0.6 or higher. For
        example, you can choose to configure a 500 node cluster that ranges between 83 shards (one primary and 5
        replicas per shard) and 500 shards (single primary and no replicas). Make sure there are enough available IP
        addresses to accommodate th

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateReplicationGroupRequest | ActionCreateReplicationGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_replication_group_error_mapper,
            request_options=request_options,
        )

    async def delete_cache_cluster(
        self,
        body: ActionDeleteCacheClusterRequest | ActionDeleteCacheClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCacheClusterErrorBody]:
        """Deletes a previously provisioned cluster. DeleteCacheCluster deletes all associated cache nodes, node
        endpoints and the cluster itself. When you receive a successful response from this operation, Amazon ElastiCache
        immediately begins deleting the cluster; you cannot cancel or revert this operation. This operation is not valid
        for: Valkey or Redis OSS (cluster mode enabled) clusters Valkey or Redis OSS (cluster mode disabled) clusters A
        cluster that is the last read replica of a replication group A cluster that is the primary node of a replication
        group A node group (shard) that has Multi-AZ mode enabled A cluster from a Valkey or Redis OSS (cluster mode
        enabled) replication group A cluster that is not in the available state

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCacheCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteCacheClusterRequest | ActionDeleteCacheClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_cache_cluster_error_mapper,
            request_options=request_options,
        )

    async def describe_cache_clusters(
        self,
        body: ActionDescribeCacheClustersRequest | ActionDescribeCacheClustersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCacheClustersErrorBody]:
        """Returns information about all provisioned clusters if no cluster identifier is specified, or about a specific
        cache cluster if a cluster identifier is supplied. By default, abbreviated information about the clusters is
        returned. You can use the optional ShowCacheNodeInfo flag to retrieve detailed information about the cache nodes
        associated with the clusters. These details include the DNS address and port for the cache node endpoint. If the
        cluster is in the creating state, only cluster-level information is displayed until all of the nodes are
        successfully provisioned. If the cluster is in the deleting state, only cluster-level information is displayed.
        If cache nodes are currently being added to the cluster, node endpoint information and creation time for the
        additional nodes are not displayed until they are completely provisioned. When the cluster state is available,
        the cluster is ready for use. If cache nodes are currently being removed from the cluster, no endpoint
        information for the removed nodes is displayed.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCacheClusters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCacheClustersRequest | ActionDescribeCacheClustersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_cache_clusters_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_groups(
        self,
        body: ActionDescribeReplicationGroupsRequest | ActionDescribeReplicationGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationGroupsErrorBody]:
        """Returns information about a particular replication group. If no identifier is specified,
        DescribeReplicationGroups returns information about all replication groups. This operation is valid for Valkey
        or Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeReplicationGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeReplicationGroupsRequest | ActionDescribeReplicationGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_replication_groups_error_mapper,
            request_options=request_options,
        )
