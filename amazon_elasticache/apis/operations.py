from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.authorize_cache_security_group_ingress_error import (
    AuthorizeCacheSecurityGroupIngressErrorBody,
    authorize_cache_security_group_ingress_error_mapper,
)
from ..errors.complete_migration_error import CompleteMigrationErrorBody, complete_migration_error_mapper
from ..errors.copy_serverless_cache_snapshot_error import (
    CopyServerlessCacheSnapshotErrorBody,
    copy_serverless_cache_snapshot_error_mapper,
)
from ..errors.copy_snapshot_error import CopySnapshotErrorBody, copy_snapshot_error_mapper
from ..errors.decrease_node_groups_in_global_replication_group_error import (
    DecreaseNodeGroupsInGlobalReplicationGroupErrorBody,
    decrease_node_groups_in_global_replication_group_error_mapper,
)
from ..errors.decrease_replica_count_error import DecreaseReplicaCountErrorBody, decrease_replica_count_error_mapper
from ..errors.delete_replication_group_error import (
    DeleteReplicationGroupErrorBody,
    delete_replication_group_error_mapper,
)
from ..errors.describe_cache_parameters_error import (
    DescribeCacheParametersErrorBody,
    describe_cache_parameters_error_mapper,
)
from ..errors.describe_engine_default_parameters_error import (
    DescribeEngineDefaultParametersErrorBody,
    describe_engine_default_parameters_error_mapper,
)
from ..errors.describe_events_error import DescribeEventsErrorBody, describe_events_error_mapper
from ..errors.describe_reserved_cache_nodes_error import (
    DescribeReservedCacheNodesErrorBody,
    describe_reserved_cache_nodes_error_mapper,
)
from ..errors.describe_reserved_cache_nodes_offerings_error import (
    DescribeReservedCacheNodesOfferingsErrorBody,
    describe_reserved_cache_nodes_offerings_error_mapper,
)
from ..errors.describe_service_updates_error import (
    DescribeServiceUpdatesErrorBody,
    describe_service_updates_error_mapper,
)
from ..errors.failover_global_replication_group_error import (
    FailoverGlobalReplicationGroupErrorBody,
    failover_global_replication_group_error_mapper,
)
from ..errors.increase_node_groups_in_global_replication_group_error import (
    IncreaseNodeGroupsInGlobalReplicationGroupErrorBody,
    increase_node_groups_in_global_replication_group_error_mapper,
)
from ..errors.increase_replica_count_error import IncreaseReplicaCountErrorBody, increase_replica_count_error_mapper
from ..errors.list_allowed_node_type_modifications_error import (
    ListAllowedNodeTypeModificationsErrorBody,
    list_allowed_node_type_modifications_error_mapper,
)
from ..errors.modify_cache_cluster_error import ModifyCacheClusterErrorBody, modify_cache_cluster_error_mapper
from ..errors.modify_replication_group_error import (
    ModifyReplicationGroupErrorBody,
    modify_replication_group_error_mapper,
)
from ..errors.modify_replication_group_shard_configuration_error import (
    ModifyReplicationGroupShardConfigurationErrorBody,
    modify_replication_group_shard_configuration_error_mapper,
)
from ..errors.prepare_migration_error import PrepareMigrationErrorBody, prepare_migration_error_mapper
from ..errors.purchase_reserved_cache_nodes_offering_error import (
    PurchaseReservedCacheNodesOfferingErrorBody,
    purchase_reserved_cache_nodes_offering_error_mapper,
)
from ..errors.rebalance_slots_in_global_replication_group_error import (
    RebalanceSlotsInGlobalReplicationGroupErrorBody,
    rebalance_slots_in_global_replication_group_error_mapper,
)
from ..errors.reboot_cache_cluster_error import RebootCacheClusterErrorBody, reboot_cache_cluster_error_mapper
from ..errors.revoke_cache_security_group_ingress_error import (
    RevokeCacheSecurityGroupIngressErrorBody,
    revoke_cache_security_group_ingress_error_mapper,
)
from ..errors.test_failover_error import TestFailoverErrorBody, test_failover_error_mapper
from ..models.action_authorize_cache_security_group_ingress_request import (
    ActionAuthorizeCacheSecurityGroupIngressRequest,
    ActionAuthorizeCacheSecurityGroupIngressRequestDict,
)
from ..models.action_complete_migration_request import (
    ActionCompleteMigrationRequest,
    ActionCompleteMigrationRequestDict,
)
from ..models.action_copy_serverless_cache_snapshot_request import (
    ActionCopyServerlessCacheSnapshotRequest,
    ActionCopyServerlessCacheSnapshotRequestDict,
)
from ..models.action_copy_snapshot_request import ActionCopySnapshotRequest, ActionCopySnapshotRequestDict
from ..models.action_decrease_node_groups_in_global_replication_group_request import (
    ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest,
    ActionDecreaseNodeGroupsInGlobalReplicationGroupRequestDict,
)
from ..models.action_decrease_replica_count_request import (
    ActionDecreaseReplicaCountRequest,
    ActionDecreaseReplicaCountRequestDict,
)
from ..models.action_delete_replication_group_request import (
    ActionDeleteReplicationGroupRequest,
    ActionDeleteReplicationGroupRequestDict,
)
from ..models.action_describe_cache_engine_versions_request import (
    ActionDescribeCacheEngineVersionsRequest,
    ActionDescribeCacheEngineVersionsRequestDict,
)
from ..models.action_describe_cache_parameters_request import (
    ActionDescribeCacheParametersRequest,
    ActionDescribeCacheParametersRequestDict,
)
from ..models.action_describe_engine_default_parameters_request import (
    ActionDescribeEngineDefaultParametersRequest,
    ActionDescribeEngineDefaultParametersRequestDict,
)
from ..models.action_describe_events_request import ActionDescribeEventsRequest, ActionDescribeEventsRequestDict
from ..models.action_describe_reserved_cache_nodes_offerings_request import (
    ActionDescribeReservedCacheNodesOfferingsRequest,
    ActionDescribeReservedCacheNodesOfferingsRequestDict,
)
from ..models.action_describe_reserved_cache_nodes_request import (
    ActionDescribeReservedCacheNodesRequest,
    ActionDescribeReservedCacheNodesRequestDict,
)
from ..models.action_describe_service_updates_request import (
    ActionDescribeServiceUpdatesRequest,
    ActionDescribeServiceUpdatesRequestDict,
)
from ..models.action_failover_global_replication_group_request import (
    ActionFailoverGlobalReplicationGroupRequest,
    ActionFailoverGlobalReplicationGroupRequestDict,
)
from ..models.action_increase_node_groups_in_global_replication_group_request import (
    ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest,
    ActionIncreaseNodeGroupsInGlobalReplicationGroupRequestDict,
)
from ..models.action_increase_replica_count_request import (
    ActionIncreaseReplicaCountRequest,
    ActionIncreaseReplicaCountRequestDict,
)
from ..models.action_list_allowed_node_type_modifications_request import (
    ActionListAllowedNodeTypeModificationsRequest,
    ActionListAllowedNodeTypeModificationsRequestDict,
)
from ..models.action_modify_cache_cluster_request import (
    ActionModifyCacheClusterRequest,
    ActionModifyCacheClusterRequestDict,
)
from ..models.action_modify_replication_group_request import (
    ActionModifyReplicationGroupRequest,
    ActionModifyReplicationGroupRequestDict,
)
from ..models.action_modify_replication_group_shard_configuration_request import (
    ActionModifyReplicationGroupShardConfigurationRequest,
    ActionModifyReplicationGroupShardConfigurationRequestDict,
)
from ..models.action_prepare_migration_request import ActionPrepareMigrationRequest, ActionPrepareMigrationRequestDict
from ..models.action_purchase_reserved_cache_nodes_offering_request import (
    ActionPurchaseReservedCacheNodesOfferingRequest,
    ActionPurchaseReservedCacheNodesOfferingRequestDict,
)
from ..models.action_rebalance_slots_in_global_replication_group_request import (
    ActionRebalanceSlotsInGlobalReplicationGroupRequest,
    ActionRebalanceSlotsInGlobalReplicationGroupRequestDict,
)
from ..models.action_reboot_cache_cluster_request import (
    ActionRebootCacheClusterRequest,
    ActionRebootCacheClusterRequestDict,
)
from ..models.action_revoke_cache_security_group_ingress_request import (
    ActionRevokeCacheSecurityGroupIngressRequest,
    ActionRevokeCacheSecurityGroupIngressRequestDict,
)
from ..models.action_test_failover_request import ActionTestFailoverRequest, ActionTestFailoverRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def authorize_cache_security_group_ingress(
        self,
        body: ActionAuthorizeCacheSecurityGroupIngressRequest | ActionAuthorizeCacheSecurityGroupIngressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Allows network ingress to a cache security group. Applications using ElastiCache must be running on Amazon
        EC2, and Amazon EC2 security groups are used as the authorization mechanism. You cannot authorize ingress from
        an Amazon EC2 security group in one region to an ElastiCache cluster in another region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthorizationAlreadyExistsFault; InvalidCacheSecurityGroupStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException CacheSecurityGroupNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.authorize_cache_security_group_ingress(body, request_options=request_options)
        )

    def complete_migration(
        self,
        body: ActionCompleteMigrationRequest | ActionCompleteMigrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Completes the migration of data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCacheClusterStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; InvalidReplicationGroupStateFault; InvalidServerlessCacheStateFault;
                MigrationHealthFault; ReplicationGroupNotUnderMigrationFault; ServerlessCacheNotUnderMigrationFault
                ReplicationGroupNotFoundFault; ServerlessCacheNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.complete_migration(body, request_options=request_options))

    def copy_serverless_cache_snapshot(
        self,
        body: ActionCopyServerlessCacheSnapshotRequest | ActionCopyServerlessCacheSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a copy of an existing serverless cache’s snapshot. Available for Valkey, Redis OSS and Serverless
        Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidServerlessCacheSnapshotStateFault; ServerlessCacheSnapshotAlreadyExistsFault;
                ServerlessCacheSnapshotQuotaExceededFault; ServiceLinkedRoleNotFoundFault; TagQuotaPerResourceExceeded
                ServerlessCacheSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.copy_serverless_cache_snapshot(body, request_options=request_options))

    def copy_snapshot(
        self,
        body: ActionCopySnapshotRequest | ActionCopySnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Makes a copy of an existing snapshot. This operation is valid for Valkey or Redis OSS only. Users or groups
        that have permissions to use the CopySnapshot operation can create their own Amazon S3 buckets and copy
        snapshots to it. To control access to your snapshots, use an IAM policy to control who has the ability to use
        the CopySnapshot operation. For more information about using IAM to control the use of ElastiCache operations,
        see Exporting Snapshots and Authentication & Access Control. You could receive the following error messages.
        Error Messages Error Message: The S3 bucket %s is outside of the region. Solution: Create an Amazon S3 bucket in
        the same region as your snapshot. For more information, see Step 1: Create an Amazon S3 Bucket in the
        ElastiCache User Guide. Error Message: The S3 bucket %s does not exist. Solution: Create an Amazon S3 bucket in
        the same region as your snapshot. For more information, see Step 1: Create an Amazon S3 Bucket in the
        ElastiCache User Guide. Error Message: The S3 bucket %s is not owned by the authenticated user. Solution: Create
        an Amazon S3 bucket in the same region as your snapshot. For more information, see Step 1: Create an Amazon S3
        Bucke

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException; InvalidSnapshotStateFault;
                SnapshotAlreadyExistsFault; SnapshotQuotaExceededFault; TagQuotaPerResourceExceeded
                SnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.copy_snapshot(body, request_options=request_options))

    def decrease_node_groups_in_global_replication_group(
        self,
        body: (
            ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest
            | ActionDecreaseNodeGroupsInGlobalReplicationGroupRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Decreases the number of node groups in a Global datastore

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
            self._with_raw_response.decrease_node_groups_in_global_replication_group(
                body, request_options=request_options
            ),
        )

    def decrease_replica_count(
        self,
        body: ActionDecreaseReplicaCountRequest | ActionDecreaseReplicaCountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Dynamically decreases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication
        group or the number of replica nodes in one or more node groups (shards) of a Valkey or Redis OSS (cluster mode
        enabled) replication group. This operation is performed with no cluster down time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterQuotaForCustomerExceededFault; InsufficientCacheClusterCapacityFault;
                InvalidCacheClusterStateFault; InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidReplicationGroupStateFault; InvalidVPCNetworkStateFault;
                NodeGroupsPerReplicationGroupQuotaExceededFault; NodeQuotaForCustomerExceededFault; NoOperationFault;
                ServiceLinkedRoleNotFoundFault ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.decrease_replica_count(body, request_options=request_options))

    def delete_replication_group(
        self,
        body: ActionDeleteReplicationGroupRequest | ActionDeleteReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing replication group. By default, this operation deletes the entire replication group,
        including the primary/primaries and all of the read replicas. If the replication group has only one primary, you
        can optionally delete only the read replicas, while retaining the primary by setting RetainPrimaryCluster=true.
        When you receive a successful response from this operation, Amazon ElastiCache immediately begins deleting the
        selected resources; you cannot cancel or revert this operation. CreateSnapshot permission is required to create
        a final snapshot. Without this permission, the API call will fail with an Access Denied exception. This
        operation is valid for Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidReplicationGroupStateFault; SnapshotAlreadyExistsFault; SnapshotFeatureNotSupportedFault;
                SnapshotQuotaExceededFault ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_replication_group(body, request_options=request_options))

    def describe_cache_engine_versions(
        self,
        body: ActionDescribeCacheEngineVersionsRequest | ActionDescribeCacheEngineVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of the available cache engines and their versions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_cache_engine_versions(body, request_options=request_options))

    def describe_cache_parameters(
        self,
        body: ActionDescribeCacheParametersRequest | ActionDescribeCacheParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the detailed parameter list for a particular cache parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheParameterGroupNotFoundFault InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_cache_parameters(body, request_options=request_options))

    def describe_engine_default_parameters(
        self,
        body: ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the default engine and system parameter information for the specified cache engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_engine_default_parameters(body, request_options=request_options))

    def describe_events(
        self,
        body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns events related to clusters, cache security groups, and cache parameter groups. You can obtain events
        specific to a particular cluster, cache security group, or cache parameter group by providing the name as a
        parameter. By default, only the events occurring within the last hour are returned; however, you can retrieve up
        to 14 days' worth of events if necessary.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_events(body, request_options=request_options))

    def describe_reserved_cache_nodes(
        self,
        body: ActionDescribeReservedCacheNodesRequest | ActionDescribeReservedCacheNodesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about reserved cache nodes for this account, or about a specified reserved cache node.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException
                ReservedCacheNodeNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_reserved_cache_nodes(body, request_options=request_options))

    def describe_reserved_cache_nodes_offerings(
        self,
        body: ActionDescribeReservedCacheNodesOfferingsRequest | ActionDescribeReservedCacheNodesOfferingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists available reserved cache node offerings.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException
                ReservedCacheNodesOfferingNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_reserved_cache_nodes_offerings(body, request_options=request_options)
        )

    def describe_service_updates(
        self,
        body: ActionDescribeServiceUpdatesRequest | ActionDescribeServiceUpdatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details of the service updates

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ServiceUpdateNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_service_updates(body, request_options=request_options))

    def failover_global_replication_group(
        self,
        body: ActionFailoverGlobalReplicationGroupRequest | ActionFailoverGlobalReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Used to failover the primary region to a secondary region. The secondary region will become primary, and all
        other clusters will become secondary.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalReplicationGroupNotFoundFault InvalidGlobalReplicationGroupStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.failover_global_replication_group(body, request_options=request_options))

    def increase_node_groups_in_global_replication_group(
        self,
        body: (
            ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest
            | ActionIncreaseNodeGroupsInGlobalReplicationGroupRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Increase the number of node groups in the Global datastore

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
            self._with_raw_response.increase_node_groups_in_global_replication_group(
                body, request_options=request_options
            ),
        )

    def increase_replica_count(
        self,
        body: ActionIncreaseReplicaCountRequest | ActionIncreaseReplicaCountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Dynamically increases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication
        group or the number of replica nodes in one or more node groups (shards) of a Valkey or Redis OSS (cluster mode
        enabled) replication group. This operation is performed with no cluster down time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterQuotaForCustomerExceededFault; InsufficientCacheClusterCapacityFault;
                InvalidCacheClusterStateFault; InvalidKMSKeyFault; InvalidParameterCombinationException;
                InvalidParameterValueException; InvalidReplicationGroupStateFault; InvalidVPCNetworkStateFault;
                NodeGroupsPerReplicationGroupQuotaExceededFault; NodeQuotaForCustomerExceededFault; NoOperationFault
                ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.increase_replica_count(body, request_options=request_options))

    def list_allowed_node_type_modifications(
        self,
        body: ActionListAllowedNodeTypeModificationsRequest | ActionListAllowedNodeTypeModificationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all available node types that you can scale with your cluster's replication group's current node type.
        When you use the ModifyCacheCluster or ModifyReplicationGroup operations to scale your cluster or replication
        group, the value of the CacheNodeType parameter must be one of the node types returned by this operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; ReplicationGroupNotFoundFault InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_allowed_node_type_modifications(body, request_options=request_options)
        )

    def modify_cache_cluster(
        self,
        body: ActionModifyCacheClusterRequest | ActionModifyCacheClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the settings for a cluster. You can use this operation to change one or more cluster configuration
        parameters by specifying the parameters and the new values.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault
                InsufficientCacheClusterCapacityFault; InvalidCacheClusterStateFault;
                InvalidCacheSecurityGroupStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; InvalidVPCNetworkStateFault; NodeQuotaForClusterExceededFault;
                NodeQuotaForCustomerExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_cache_cluster(body, request_options=request_options))

    def modify_replication_group(
        self,
        body: ActionModifyReplicationGroupRequest | ActionModifyReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the settings for a replication group. This is limited to Valkey and Redis OSS 7 and above. Scaling
        for Valkey or Redis OSS (cluster mode enabled) in the ElastiCache User Guide
        ModifyReplicationGroupShardConfiguration in the ElastiCache API Reference This operation is valid for Valkey or
        Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault;
                ReplicationGroupNotFoundFault; UserGroupNotFoundFault InsufficientCacheClusterCapacityFault;
                InvalidCacheClusterStateFault; InvalidCacheSecurityGroupStateFault; InvalidKMSKeyFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidReplicationGroupStateFault;
                InvalidUserGroupStateFault; InvalidVPCNetworkStateFault; NodeQuotaForClusterExceededFault;
                NodeQuotaForCustomerExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_replication_group(body, request_options=request_options))

    def modify_replication_group_shard_configuration(
        self,
        body: (
            ActionModifyReplicationGroupShardConfigurationRequest
            | ActionModifyReplicationGroupShardConfigurationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a replication group's shards (node groups) by allowing you to add shards, remove shards, or
        rebalance the keyspaces among existing shards.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCacheClusterCapacityFault; InvalidCacheClusterStateFault; InvalidKMSKeyFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidReplicationGroupStateFault;
                InvalidVPCNetworkStateFault; NodeGroupsPerReplicationGroupQuotaExceededFault;
                NodeQuotaForCustomerExceededFault ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_replication_group_shard_configuration(body, request_options=request_options)
        )

    def prepare_migration(
        self,
        body: ActionPrepareMigrationRequest | ActionPrepareMigrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Prepares the serverless cache for data migration by validating the configuration and setting up the migration
        resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidServerlessCacheStateFault;
                ServerlessCacheAlreadyUnderMigrationFault ServerlessCacheNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.prepare_migration(body, request_options=request_options))

    def purchase_reserved_cache_nodes_offering(
        self,
        body: ActionPurchaseReservedCacheNodesOfferingRequest | ActionPurchaseReservedCacheNodesOfferingRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Allows you to purchase a reserved cache node offering. Reserved nodes are not eligible for cancellation and
        are non-refundable. For more information, see Managing Costs with Reserved Nodes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                ReservedCacheNodeQuotaExceededFault; TagQuotaPerResourceExceeded ReservedCacheNodeAlreadyExistsFault;
                ReservedCacheNodesOfferingNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.purchase_reserved_cache_nodes_offering(body, request_options=request_options)
        )

    def rebalance_slots_in_global_replication_group(
        self,
        body: (
            ActionRebalanceSlotsInGlobalReplicationGroupRequest
            | ActionRebalanceSlotsInGlobalReplicationGroupRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Redistribute slots to ensure uniform distribution across existing shards in the cluster.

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
            self._with_raw_response.rebalance_slots_in_global_replication_group(body, request_options=request_options)
        )

    def reboot_cache_cluster(
        self,
        body: ActionRebootCacheClusterRequest | ActionRebootCacheClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Reboots some, or all, of the cache nodes within a provisioned cluster. This operation applies any modified
        cache parameter groups to the cluster. The reboot operation takes place as soon as possible, and results in a
        momentary outage to the cluster. During the reboot, the cluster status is set to REBOOTING. The reboot causes
        the contents of the cache (for each cache node being rebooted) to be lost. When the reboot is complete, a
        cluster event is created. Rebooting a cluster is currently supported on Memcached, Valkey and Redis OSS (cluster
        mode disabled) clusters. Rebooting is not supported on Valkey or Redis OSS (cluster mode enabled) clusters. If
        you make changes to parameters that require a Valkey or Redis OSS (cluster mode enabled) cluster reboot for the
        changes to be applied, see Rebooting a Cluster for an alternate process.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault InvalidCacheClusterStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reboot_cache_cluster(body, request_options=request_options))

    def revoke_cache_security_group_ingress(
        self,
        body: ActionRevokeCacheSecurityGroupIngressRequest | ActionRevokeCacheSecurityGroupIngressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Revokes ingress from a cache security group. Use this operation to disallow access from an Amazon EC2
        security group that had been previously authorized.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthorizationNotFoundFault; CacheSecurityGroupNotFoundFault InvalidCacheSecurityGroupStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.revoke_cache_security_group_ingress(body, request_options=request_options)
        )

    def test_failover(
        self,
        body: ActionTestFailoverRequest | ActionTestFailoverRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Represents the input of a TestFailover operation which tests automatic failover on a specified node group
        (called shard in the console) in a replication group (called cluster in the console). This API is designed for
        testing the behavior of your application in case of ElastiCache failover. It is not designed to be an
        operational tool for initiating a failover to overcome a problem you may have with the cluster. Moreover, in
        certain conditions such as large-scale operational events, Amazon may block this API. Note the following A
        customer can use this operation to test automatic failover on up to 15 shards (called node groups in the
        ElastiCache API and Amazon CLI) in any rolling 24-hour period. If calling this operation on shards in different
        clusters (called replication groups in the API and CLI), the calls can be made concurrently. If calling this
        operation multiple times on different shards in the same Valkey or Redis OSS (cluster mode enabled) replication
        group, the first node replacement must complete before a subsequent call can be made. To determine whether the
        node replacement is complete you can check Events using the Amazon ElastiCache console, the Amazon CLI, or the
        Elast

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: APICallRateForCustomerExceededFault; InvalidCacheClusterStateFault; InvalidKMSKeyFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidReplicationGroupStateFault;
                TestFailoverNotAvailableFault NodeGroupNotFoundFault; ReplicationGroupNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.test_failover(body, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def authorize_cache_security_group_ingress(
        self,
        body: ActionAuthorizeCacheSecurityGroupIngressRequest | ActionAuthorizeCacheSecurityGroupIngressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Allows network ingress to a cache security group. Applications using ElastiCache must be running on Amazon
        EC2, and Amazon EC2 security groups are used as the authorization mechanism. You cannot authorize ingress from
        an Amazon EC2 security group in one region to an ElastiCache cluster in another region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthorizationAlreadyExistsFault; InvalidCacheSecurityGroupStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException CacheSecurityGroupNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.authorize_cache_security_group_ingress(body, request_options=request_options)
        )

    async def complete_migration(
        self,
        body: ActionCompleteMigrationRequest | ActionCompleteMigrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Completes the migration of data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCacheClusterStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; InvalidReplicationGroupStateFault; InvalidServerlessCacheStateFault;
                MigrationHealthFault; ReplicationGroupNotUnderMigrationFault; ServerlessCacheNotUnderMigrationFault
                ReplicationGroupNotFoundFault; ServerlessCacheNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.complete_migration(body, request_options=request_options))

    async def copy_serverless_cache_snapshot(
        self,
        body: ActionCopyServerlessCacheSnapshotRequest | ActionCopyServerlessCacheSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a copy of an existing serverless cache’s snapshot. Available for Valkey, Redis OSS and Serverless
        Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidServerlessCacheSnapshotStateFault; ServerlessCacheSnapshotAlreadyExistsFault;
                ServerlessCacheSnapshotQuotaExceededFault; ServiceLinkedRoleNotFoundFault; TagQuotaPerResourceExceeded
                ServerlessCacheSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.copy_serverless_cache_snapshot(body, request_options=request_options)
        )

    async def copy_snapshot(
        self,
        body: ActionCopySnapshotRequest | ActionCopySnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Makes a copy of an existing snapshot. This operation is valid for Valkey or Redis OSS only. Users or groups
        that have permissions to use the CopySnapshot operation can create their own Amazon S3 buckets and copy
        snapshots to it. To control access to your snapshots, use an IAM policy to control who has the ability to use
        the CopySnapshot operation. For more information about using IAM to control the use of ElastiCache operations,
        see Exporting Snapshots and Authentication & Access Control. You could receive the following error messages.
        Error Messages Error Message: The S3 bucket %s is outside of the region. Solution: Create an Amazon S3 bucket in
        the same region as your snapshot. For more information, see Step 1: Create an Amazon S3 Bucket in the
        ElastiCache User Guide. Error Message: The S3 bucket %s does not exist. Solution: Create an Amazon S3 bucket in
        the same region as your snapshot. For more information, see Step 1: Create an Amazon S3 Bucket in the
        ElastiCache User Guide. Error Message: The S3 bucket %s is not owned by the authenticated user. Solution: Create
        an Amazon S3 bucket in the same region as your snapshot. For more information, see Step 1: Create an Amazon S3
        Bucke

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException; InvalidSnapshotStateFault;
                SnapshotAlreadyExistsFault; SnapshotQuotaExceededFault; TagQuotaPerResourceExceeded
                SnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.copy_snapshot(body, request_options=request_options))

    async def decrease_node_groups_in_global_replication_group(
        self,
        body: (
            ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest
            | ActionDecreaseNodeGroupsInGlobalReplicationGroupRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Decreases the number of node groups in a Global datastore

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
            await self._with_raw_response.decrease_node_groups_in_global_replication_group(
                body, request_options=request_options
            ),
        )

    async def decrease_replica_count(
        self,
        body: ActionDecreaseReplicaCountRequest | ActionDecreaseReplicaCountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Dynamically decreases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication
        group or the number of replica nodes in one or more node groups (shards) of a Valkey or Redis OSS (cluster mode
        enabled) replication group. This operation is performed with no cluster down time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterQuotaForCustomerExceededFault; InsufficientCacheClusterCapacityFault;
                InvalidCacheClusterStateFault; InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidReplicationGroupStateFault; InvalidVPCNetworkStateFault;
                NodeGroupsPerReplicationGroupQuotaExceededFault; NodeQuotaForCustomerExceededFault; NoOperationFault;
                ServiceLinkedRoleNotFoundFault ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.decrease_replica_count(body, request_options=request_options))

    async def delete_replication_group(
        self,
        body: ActionDeleteReplicationGroupRequest | ActionDeleteReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing replication group. By default, this operation deletes the entire replication group,
        including the primary/primaries and all of the read replicas. If the replication group has only one primary, you
        can optionally delete only the read replicas, while retaining the primary by setting RetainPrimaryCluster=true.
        When you receive a successful response from this operation, Amazon ElastiCache immediately begins deleting the
        selected resources; you cannot cancel or revert this operation. CreateSnapshot permission is required to create
        a final snapshot. Without this permission, the API call will fail with an Access Denied exception. This
        operation is valid for Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                InvalidReplicationGroupStateFault; SnapshotAlreadyExistsFault; SnapshotFeatureNotSupportedFault;
                SnapshotQuotaExceededFault ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_replication_group(body, request_options=request_options))

    async def describe_cache_engine_versions(
        self,
        body: ActionDescribeCacheEngineVersionsRequest | ActionDescribeCacheEngineVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of the available cache engines and their versions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_cache_engine_versions(body, request_options=request_options)
        )

    async def describe_cache_parameters(
        self,
        body: ActionDescribeCacheParametersRequest | ActionDescribeCacheParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the detailed parameter list for a particular cache parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheParameterGroupNotFoundFault InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_cache_parameters(body, request_options=request_options))

    async def describe_engine_default_parameters(
        self,
        body: ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the default engine and system parameter information for the specified cache engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_engine_default_parameters(body, request_options=request_options)
        )

    async def describe_events(
        self,
        body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns events related to clusters, cache security groups, and cache parameter groups. You can obtain events
        specific to a particular cluster, cache security group, or cache parameter group by providing the name as a
        parameter. By default, only the events occurring within the last hour are returned; however, you can retrieve up
        to 14 days' worth of events if necessary.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_events(body, request_options=request_options))

    async def describe_reserved_cache_nodes(
        self,
        body: ActionDescribeReservedCacheNodesRequest | ActionDescribeReservedCacheNodesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about reserved cache nodes for this account, or about a specified reserved cache node.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException
                ReservedCacheNodeNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_reserved_cache_nodes(body, request_options=request_options)
        )

    async def describe_reserved_cache_nodes_offerings(
        self,
        body: ActionDescribeReservedCacheNodesOfferingsRequest | ActionDescribeReservedCacheNodesOfferingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists available reserved cache node offerings.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException
                ReservedCacheNodesOfferingNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_reserved_cache_nodes_offerings(body, request_options=request_options)
        )

    async def describe_service_updates(
        self,
        body: ActionDescribeServiceUpdatesRequest | ActionDescribeServiceUpdatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details of the service updates

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException ServiceUpdateNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_service_updates(body, request_options=request_options))

    async def failover_global_replication_group(
        self,
        body: ActionFailoverGlobalReplicationGroupRequest | ActionFailoverGlobalReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Used to failover the primary region to a secondary region. The secondary region will become primary, and all
        other clusters will become secondary.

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
            await self._with_raw_response.failover_global_replication_group(body, request_options=request_options)
        )

    async def increase_node_groups_in_global_replication_group(
        self,
        body: (
            ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest
            | ActionIncreaseNodeGroupsInGlobalReplicationGroupRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Increase the number of node groups in the Global datastore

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
            await self._with_raw_response.increase_node_groups_in_global_replication_group(
                body, request_options=request_options
            ),
        )

    async def increase_replica_count(
        self,
        body: ActionIncreaseReplicaCountRequest | ActionIncreaseReplicaCountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Dynamically increases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication
        group or the number of replica nodes in one or more node groups (shards) of a Valkey or Redis OSS (cluster mode
        enabled) replication group. This operation is performed with no cluster down time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterQuotaForCustomerExceededFault; InsufficientCacheClusterCapacityFault;
                InvalidCacheClusterStateFault; InvalidKMSKeyFault; InvalidParameterCombinationException;
                InvalidParameterValueException; InvalidReplicationGroupStateFault; InvalidVPCNetworkStateFault;
                NodeGroupsPerReplicationGroupQuotaExceededFault; NodeQuotaForCustomerExceededFault; NoOperationFault
                ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.increase_replica_count(body, request_options=request_options))

    async def list_allowed_node_type_modifications(
        self,
        body: ActionListAllowedNodeTypeModificationsRequest | ActionListAllowedNodeTypeModificationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all available node types that you can scale with your cluster's replication group's current node type.
        When you use the ModifyCacheCluster or ModifyReplicationGroup operations to scale your cluster or replication
        group, the value of the CacheNodeType parameter must be one of the node types returned by this operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; ReplicationGroupNotFoundFault InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_allowed_node_type_modifications(body, request_options=request_options)
        )

    async def modify_cache_cluster(
        self,
        body: ActionModifyCacheClusterRequest | ActionModifyCacheClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the settings for a cluster. You can use this operation to change one or more cluster configuration
        parameters by specifying the parameters and the new values.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault
                InsufficientCacheClusterCapacityFault; InvalidCacheClusterStateFault;
                InvalidCacheSecurityGroupStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; InvalidVPCNetworkStateFault; NodeQuotaForClusterExceededFault;
                NodeQuotaForCustomerExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_cache_cluster(body, request_options=request_options))

    async def modify_replication_group(
        self,
        body: ActionModifyReplicationGroupRequest | ActionModifyReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the settings for a replication group. This is limited to Valkey and Redis OSS 7 and above. Scaling
        for Valkey or Redis OSS (cluster mode enabled) in the ElastiCache User Guide
        ModifyReplicationGroupShardConfiguration in the ElastiCache API Reference This operation is valid for Valkey or
        Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault; CacheParameterGroupNotFoundFault; CacheSecurityGroupNotFoundFault;
                ReplicationGroupNotFoundFault; UserGroupNotFoundFault InsufficientCacheClusterCapacityFault;
                InvalidCacheClusterStateFault; InvalidCacheSecurityGroupStateFault; InvalidKMSKeyFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidReplicationGroupStateFault;
                InvalidUserGroupStateFault; InvalidVPCNetworkStateFault; NodeQuotaForClusterExceededFault;
                NodeQuotaForCustomerExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_replication_group(body, request_options=request_options))

    async def modify_replication_group_shard_configuration(
        self,
        body: (
            ActionModifyReplicationGroupShardConfigurationRequest
            | ActionModifyReplicationGroupShardConfigurationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a replication group's shards (node groups) by allowing you to add shards, remove shards, or
        rebalance the keyspaces among existing shards.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCacheClusterCapacityFault; InvalidCacheClusterStateFault; InvalidKMSKeyFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidReplicationGroupStateFault;
                InvalidVPCNetworkStateFault; NodeGroupsPerReplicationGroupQuotaExceededFault;
                NodeQuotaForCustomerExceededFault ReplicationGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_replication_group_shard_configuration(
                body, request_options=request_options
            ),
        )

    async def prepare_migration(
        self,
        body: ActionPrepareMigrationRequest | ActionPrepareMigrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Prepares the serverless cache for data migration by validating the configuration and setting up the migration
        resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidServerlessCacheStateFault;
                ServerlessCacheAlreadyUnderMigrationFault ServerlessCacheNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.prepare_migration(body, request_options=request_options))

    async def purchase_reserved_cache_nodes_offering(
        self,
        body: ActionPurchaseReservedCacheNodesOfferingRequest | ActionPurchaseReservedCacheNodesOfferingRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Allows you to purchase a reserved cache node offering. Reserved nodes are not eligible for cancellation and
        are non-refundable. For more information, see Managing Costs with Reserved Nodes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                ReservedCacheNodeQuotaExceededFault; TagQuotaPerResourceExceeded ReservedCacheNodeAlreadyExistsFault;
                ReservedCacheNodesOfferingNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.purchase_reserved_cache_nodes_offering(body, request_options=request_options)
        )

    async def rebalance_slots_in_global_replication_group(
        self,
        body: (
            ActionRebalanceSlotsInGlobalReplicationGroupRequest
            | ActionRebalanceSlotsInGlobalReplicationGroupRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Redistribute slots to ensure uniform distribution across existing shards in the cluster.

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
            await self._with_raw_response.rebalance_slots_in_global_replication_group(
                body, request_options=request_options
            ),
        )

    async def reboot_cache_cluster(
        self,
        body: ActionRebootCacheClusterRequest | ActionRebootCacheClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Reboots some, or all, of the cache nodes within a provisioned cluster. This operation applies any modified
        cache parameter groups to the cluster. The reboot operation takes place as soon as possible, and results in a
        momentary outage to the cluster. During the reboot, the cluster status is set to REBOOTING. The reboot causes
        the contents of the cache (for each cache node being rebooted) to be lost. When the reboot is complete, a
        cluster event is created. Rebooting a cluster is currently supported on Memcached, Valkey and Redis OSS (cluster
        mode disabled) clusters. Rebooting is not supported on Valkey or Redis OSS (cluster mode enabled) clusters. If
        you make changes to parameters that require a Valkey or Redis OSS (cluster mode enabled) cluster reboot for the
        changes to be applied, see Rebooting a Cluster for an alternate process.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CacheClusterNotFoundFault InvalidCacheClusterStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reboot_cache_cluster(body, request_options=request_options))

    async def revoke_cache_security_group_ingress(
        self,
        body: ActionRevokeCacheSecurityGroupIngressRequest | ActionRevokeCacheSecurityGroupIngressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Revokes ingress from a cache security group. Use this operation to disallow access from an Amazon EC2
        security group that had been previously authorized.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthorizationNotFoundFault; CacheSecurityGroupNotFoundFault InvalidCacheSecurityGroupStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.revoke_cache_security_group_ingress(body, request_options=request_options)
        )

    async def test_failover(
        self,
        body: ActionTestFailoverRequest | ActionTestFailoverRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Represents the input of a TestFailover operation which tests automatic failover on a specified node group
        (called shard in the console) in a replication group (called cluster in the console). This API is designed for
        testing the behavior of your application in case of ElastiCache failover. It is not designed to be an
        operational tool for initiating a failover to overcome a problem you may have with the cluster. Moreover, in
        certain conditions such as large-scale operational events, Amazon may block this API. Note the following A
        customer can use this operation to test automatic failover on up to 15 shards (called node groups in the
        ElastiCache API and Amazon CLI) in any rolling 24-hour period. If calling this operation on shards in different
        clusters (called replication groups in the API and CLI), the calls can be made concurrently. If calling this
        operation multiple times on different shards in the same Valkey or Redis OSS (cluster mode enabled) replication
        group, the first node replacement must complete before a subsequent call can be made. To determine whether the
        node replacement is complete you can check Events using the Amazon ElastiCache console, the Amazon CLI, or the
        Elast

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: APICallRateForCustomerExceededFault; InvalidCacheClusterStateFault; InvalidKMSKeyFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidReplicationGroupStateFault;
                TestFailoverNotAvailableFault NodeGroupNotFoundFault; ReplicationGroupNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.test_failover(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def authorize_cache_security_group_ingress(
        self,
        body: ActionAuthorizeCacheSecurityGroupIngressRequest | ActionAuthorizeCacheSecurityGroupIngressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AuthorizeCacheSecurityGroupIngressErrorBody]:
        """Allows network ingress to a cache security group. Applications using ElastiCache must be running on Amazon
        EC2, and Amazon EC2 security groups are used as the authorization mechanism. You cannot authorize ingress from
        an Amazon EC2 security group in one region to an ElastiCache cluster in another region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AuthorizeCacheSecurityGroupIngress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAuthorizeCacheSecurityGroupIngressRequest
                        | ActionAuthorizeCacheSecurityGroupIngressRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=authorize_cache_security_group_ingress_error_mapper,
            request_options=request_options,
        )

    def complete_migration(
        self,
        body: ActionCompleteMigrationRequest | ActionCompleteMigrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CompleteMigrationErrorBody]:
        """Completes the migration of data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CompleteMigration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCompleteMigrationRequest | ActionCompleteMigrationRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=complete_migration_error_mapper,
            request_options=request_options,
        )

    def copy_serverless_cache_snapshot(
        self,
        body: ActionCopyServerlessCacheSnapshotRequest | ActionCopyServerlessCacheSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyServerlessCacheSnapshotErrorBody]:
        """Creates a copy of an existing serverless cache’s snapshot. Available for Valkey, Redis OSS and Serverless
        Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopyServerlessCacheSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCopyServerlessCacheSnapshotRequest | ActionCopyServerlessCacheSnapshotRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=copy_serverless_cache_snapshot_error_mapper,
            request_options=request_options,
        )

    def copy_snapshot(
        self,
        body: ActionCopySnapshotRequest | ActionCopySnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopySnapshotErrorBody]:
        """Makes a copy of an existing snapshot. This operation is valid for Valkey or Redis OSS only. Users or groups
        that have permissions to use the CopySnapshot operation can create their own Amazon S3 buckets and copy
        snapshots to it. To control access to your snapshots, use an IAM policy to control who has the ability to use
        the CopySnapshot operation. For more information about using IAM to control the use of ElastiCache operations,
        see Exporting Snapshots and Authentication & Access Control. You could receive the following error messages.
        Error Messages Error Message: The S3 bucket %s is outside of the region. Solution: Create an Amazon S3 bucket in
        the same region as your snapshot. For more information, see Step 1: Create an Amazon S3 Bucket in the
        ElastiCache User Guide. Error Message: The S3 bucket %s does not exist. Solution: Create an Amazon S3 bucket in
        the same region as your snapshot. For more information, see Step 1: Create an Amazon S3 Bucket in the
        ElastiCache User Guide. Error Message: The S3 bucket %s is not owned by the authenticated user. Solution: Create
        an Amazon S3 bucket in the same region as your snapshot. For more information, see Step 1: Create an Amazon S3
        Bucke

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopySnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCopySnapshotRequest | ActionCopySnapshotRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=copy_snapshot_error_mapper,
            request_options=request_options,
        )

    def decrease_node_groups_in_global_replication_group(
        self,
        body: (
            ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest
            | ActionDecreaseNodeGroupsInGlobalReplicationGroupRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DecreaseNodeGroupsInGlobalReplicationGroupErrorBody]:
        """Decreases the number of node groups in a Global datastore

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DecreaseNodeGroupsInGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest
                        | ActionDecreaseNodeGroupsInGlobalReplicationGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=decrease_node_groups_in_global_replication_group_error_mapper,
            request_options=request_options,
        )

    def decrease_replica_count(
        self,
        body: ActionDecreaseReplicaCountRequest | ActionDecreaseReplicaCountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DecreaseReplicaCountErrorBody]:
        """Dynamically decreases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication
        group or the number of replica nodes in one or more node groups (shards) of a Valkey or Redis OSS (cluster mode
        enabled) replication group. This operation is performed with no cluster down time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DecreaseReplicaCount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDecreaseReplicaCountRequest | ActionDecreaseReplicaCountRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=decrease_replica_count_error_mapper,
            request_options=request_options,
        )

    def delete_replication_group(
        self,
        body: ActionDeleteReplicationGroupRequest | ActionDeleteReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationGroupErrorBody]:
        """Deletes an existing replication group. By default, this operation deletes the entire replication group,
        including the primary/primaries and all of the read replicas. If the replication group has only one primary, you
        can optionally delete only the read replicas, while retaining the primary by setting RetainPrimaryCluster=true.
        When you receive a successful response from this operation, Amazon ElastiCache immediately begins deleting the
        selected resources; you cannot cancel or revert this operation. CreateSnapshot permission is required to create
        a final snapshot. Without this permission, the API call will fail with an Access Denied exception. This
        operation is valid for Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteReplicationGroupRequest | ActionDeleteReplicationGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_replication_group_error_mapper,
            request_options=request_options,
        )

    def describe_cache_engine_versions(
        self,
        body: ActionDescribeCacheEngineVersionsRequest | ActionDescribeCacheEngineVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a list of the available cache engines and their versions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCacheEngineVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCacheEngineVersionsRequest | ActionDescribeCacheEngineVersionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_cache_parameters(
        self,
        body: ActionDescribeCacheParametersRequest | ActionDescribeCacheParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCacheParametersErrorBody]:
        """Returns the detailed parameter list for a particular cache parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCacheParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCacheParametersRequest | ActionDescribeCacheParametersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_cache_parameters_error_mapper,
            request_options=request_options,
        )

    def describe_engine_default_parameters(
        self,
        body: ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEngineDefaultParametersErrorBody]:
        """Returns the default engine and system parameter information for the specified cache engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEngineDefaultParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_engine_default_parameters_error_mapper,
            request_options=request_options,
        )

    def describe_events(
        self,
        body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventsErrorBody]:
        """Returns events related to clusters, cache security groups, and cache parameter groups. You can obtain events
        specific to a particular cluster, cache security group, or cache parameter group by providing the name as a
        parameter. By default, only the events occurring within the last hour are returned; however, you can retrieve up
        to 14 days' worth of events if necessary.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEvents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeEventsRequest | ActionDescribeEventsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_events_error_mapper,
            request_options=request_options,
        )

    def describe_reserved_cache_nodes(
        self,
        body: ActionDescribeReservedCacheNodesRequest | ActionDescribeReservedCacheNodesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReservedCacheNodesErrorBody]:
        """Returns information about reserved cache nodes for this account, or about a specified reserved cache node.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeReservedCacheNodes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeReservedCacheNodesRequest | ActionDescribeReservedCacheNodesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_reserved_cache_nodes_error_mapper,
            request_options=request_options,
        )

    def describe_reserved_cache_nodes_offerings(
        self,
        body: ActionDescribeReservedCacheNodesOfferingsRequest | ActionDescribeReservedCacheNodesOfferingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReservedCacheNodesOfferingsErrorBody]:
        """Lists available reserved cache node offerings.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeReservedCacheNodesOfferings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeReservedCacheNodesOfferingsRequest
                        | ActionDescribeReservedCacheNodesOfferingsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_reserved_cache_nodes_offerings_error_mapper,
            request_options=request_options,
        )

    def describe_service_updates(
        self,
        body: ActionDescribeServiceUpdatesRequest | ActionDescribeServiceUpdatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServiceUpdatesErrorBody]:
        """Returns details of the service updates

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeServiceUpdates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeServiceUpdatesRequest | ActionDescribeServiceUpdatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_service_updates_error_mapper,
            request_options=request_options,
        )

    def failover_global_replication_group(
        self,
        body: ActionFailoverGlobalReplicationGroupRequest | ActionFailoverGlobalReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, FailoverGlobalReplicationGroupErrorBody]:
        """Used to failover the primary region to a secondary region. The secondary region will become primary, and all
        other clusters will become secondary.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=FailoverGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionFailoverGlobalReplicationGroupRequest | ActionFailoverGlobalReplicationGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=failover_global_replication_group_error_mapper,
            request_options=request_options,
        )

    def increase_node_groups_in_global_replication_group(
        self,
        body: (
            ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest
            | ActionIncreaseNodeGroupsInGlobalReplicationGroupRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IncreaseNodeGroupsInGlobalReplicationGroupErrorBody]:
        """Increase the number of node groups in the Global datastore

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=IncreaseNodeGroupsInGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest
                        | ActionIncreaseNodeGroupsInGlobalReplicationGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=increase_node_groups_in_global_replication_group_error_mapper,
            request_options=request_options,
        )

    def increase_replica_count(
        self,
        body: ActionIncreaseReplicaCountRequest | ActionIncreaseReplicaCountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IncreaseReplicaCountErrorBody]:
        """Dynamically increases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication
        group or the number of replica nodes in one or more node groups (shards) of a Valkey or Redis OSS (cluster mode
        enabled) replication group. This operation is performed with no cluster down time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=IncreaseReplicaCount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionIncreaseReplicaCountRequest | ActionIncreaseReplicaCountRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=increase_replica_count_error_mapper,
            request_options=request_options,
        )

    def list_allowed_node_type_modifications(
        self,
        body: ActionListAllowedNodeTypeModificationsRequest | ActionListAllowedNodeTypeModificationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAllowedNodeTypeModificationsErrorBody]:
        """Lists all available node types that you can scale with your cluster's replication group's current node type.
        When you use the ModifyCacheCluster or ModifyReplicationGroup operations to scale your cluster or replication
        group, the value of the CacheNodeType parameter must be one of the node types returned by this operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListAllowedNodeTypeModifications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionListAllowedNodeTypeModificationsRequest | ActionListAllowedNodeTypeModificationsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_allowed_node_type_modifications_error_mapper,
            request_options=request_options,
        )

    def modify_cache_cluster(
        self,
        body: ActionModifyCacheClusterRequest | ActionModifyCacheClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyCacheClusterErrorBody]:
        """Modifies the settings for a cluster. You can use this operation to change one or more cluster configuration
        parameters by specifying the parameters and the new values.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyCacheCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyCacheClusterRequest | ActionModifyCacheClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_cache_cluster_error_mapper,
            request_options=request_options,
        )

    def modify_replication_group(
        self,
        body: ActionModifyReplicationGroupRequest | ActionModifyReplicationGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationGroupErrorBody]:
        """Modifies the settings for a replication group. This is limited to Valkey and Redis OSS 7 and above. Scaling
        for Valkey or Redis OSS (cluster mode enabled) in the ElastiCache User Guide
        ModifyReplicationGroupShardConfiguration in the ElastiCache API Reference This operation is valid for Valkey or
        Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyReplicationGroupRequest | ActionModifyReplicationGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_replication_group_error_mapper,
            request_options=request_options,
        )

    def modify_replication_group_shard_configuration(
        self,
        body: (
            ActionModifyReplicationGroupShardConfigurationRequest
            | ActionModifyReplicationGroupShardConfigurationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationGroupShardConfigurationErrorBody]:
        """Modifies a replication group's shards (node groups) by allowing you to add shards, remove shards, or
        rebalance the keyspaces among existing shards.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyReplicationGroupShardConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyReplicationGroupShardConfigurationRequest
                        | ActionModifyReplicationGroupShardConfigurationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_replication_group_shard_configuration_error_mapper,
            request_options=request_options,
        )

    def prepare_migration(
        self,
        body: ActionPrepareMigrationRequest | ActionPrepareMigrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PrepareMigrationErrorBody]:
        """Prepares the serverless cache for data migration by validating the configuration and setting up the migration
        resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PrepareMigration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPrepareMigrationRequest | ActionPrepareMigrationRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=prepare_migration_error_mapper,
            request_options=request_options,
        )

    def purchase_reserved_cache_nodes_offering(
        self,
        body: ActionPurchaseReservedCacheNodesOfferingRequest | ActionPurchaseReservedCacheNodesOfferingRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PurchaseReservedCacheNodesOfferingErrorBody]:
        """Allows you to purchase a reserved cache node offering. Reserved nodes are not eligible for cancellation and
        are non-refundable. For more information, see Managing Costs with Reserved Nodes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PurchaseReservedCacheNodesOffering"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionPurchaseReservedCacheNodesOfferingRequest
                        | ActionPurchaseReservedCacheNodesOfferingRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=purchase_reserved_cache_nodes_offering_error_mapper,
            request_options=request_options,
        )

    def rebalance_slots_in_global_replication_group(
        self,
        body: (
            ActionRebalanceSlotsInGlobalReplicationGroupRequest
            | ActionRebalanceSlotsInGlobalReplicationGroupRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebalanceSlotsInGlobalReplicationGroupErrorBody]:
        """Redistribute slots to ensure uniform distribution across existing shards in the cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RebalanceSlotsInGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRebalanceSlotsInGlobalReplicationGroupRequest
                        | ActionRebalanceSlotsInGlobalReplicationGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=rebalance_slots_in_global_replication_group_error_mapper,
            request_options=request_options,
        )

    def reboot_cache_cluster(
        self,
        body: ActionRebootCacheClusterRequest | ActionRebootCacheClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootCacheClusterErrorBody]:
        """Reboots some, or all, of the cache nodes within a provisioned cluster. This operation applies any modified
        cache parameter groups to the cluster. The reboot operation takes place as soon as possible, and results in a
        momentary outage to the cluster. During the reboot, the cluster status is set to REBOOTING. The reboot causes
        the contents of the cache (for each cache node being rebooted) to be lost. When the reboot is complete, a
        cluster event is created. Rebooting a cluster is currently supported on Memcached, Valkey and Redis OSS (cluster
        mode disabled) clusters. Rebooting is not supported on Valkey or Redis OSS (cluster mode enabled) clusters. If
        you make changes to parameters that require a Valkey or Redis OSS (cluster mode enabled) cluster reboot for the
        changes to be applied, see Rebooting a Cluster for an alternate process.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RebootCacheCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRebootCacheClusterRequest | ActionRebootCacheClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reboot_cache_cluster_error_mapper,
            request_options=request_options,
        )

    def revoke_cache_security_group_ingress(
        self,
        body: ActionRevokeCacheSecurityGroupIngressRequest | ActionRevokeCacheSecurityGroupIngressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RevokeCacheSecurityGroupIngressErrorBody]:
        """Revokes ingress from a cache security group. Use this operation to disallow access from an Amazon EC2
        security group that had been previously authorized.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RevokeCacheSecurityGroupIngress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRevokeCacheSecurityGroupIngressRequest | ActionRevokeCacheSecurityGroupIngressRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=revoke_cache_security_group_ingress_error_mapper,
            request_options=request_options,
        )

    def test_failover(
        self,
        body: ActionTestFailoverRequest | ActionTestFailoverRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TestFailoverErrorBody]:
        """Represents the input of a TestFailover operation which tests automatic failover on a specified node group
        (called shard in the console) in a replication group (called cluster in the console). This API is designed for
        testing the behavior of your application in case of ElastiCache failover. It is not designed to be an
        operational tool for initiating a failover to overcome a problem you may have with the cluster. Moreover, in
        certain conditions such as large-scale operational events, Amazon may block this API. Note the following A
        customer can use this operation to test automatic failover on up to 15 shards (called node groups in the
        ElastiCache API and Amazon CLI) in any rolling 24-hour period. If calling this operation on shards in different
        clusters (called replication groups in the API and CLI), the calls can be made concurrently. If calling this
        operation multiple times on different shards in the same Valkey or Redis OSS (cluster mode enabled) replication
        group, the first node replacement must complete before a subsequent call can be made. To determine whether the
        node replacement is complete you can check Events using the Amazon ElastiCache console, the Amazon CLI, or the
        Elast

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TestFailover"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTestFailoverRequest | ActionTestFailoverRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=test_failover_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def authorize_cache_security_group_ingress(
        self,
        body: ActionAuthorizeCacheSecurityGroupIngressRequest | ActionAuthorizeCacheSecurityGroupIngressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AuthorizeCacheSecurityGroupIngressErrorBody]:
        """Allows network ingress to a cache security group. Applications using ElastiCache must be running on Amazon
        EC2, and Amazon EC2 security groups are used as the authorization mechanism. You cannot authorize ingress from
        an Amazon EC2 security group in one region to an ElastiCache cluster in another region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AuthorizeCacheSecurityGroupIngress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAuthorizeCacheSecurityGroupIngressRequest
                        | ActionAuthorizeCacheSecurityGroupIngressRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=authorize_cache_security_group_ingress_error_mapper,
            request_options=request_options,
        )

    async def complete_migration(
        self,
        body: ActionCompleteMigrationRequest | ActionCompleteMigrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CompleteMigrationErrorBody]:
        """Completes the migration of data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CompleteMigration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCompleteMigrationRequest | ActionCompleteMigrationRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=complete_migration_error_mapper,
            request_options=request_options,
        )

    async def copy_serverless_cache_snapshot(
        self,
        body: ActionCopyServerlessCacheSnapshotRequest | ActionCopyServerlessCacheSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyServerlessCacheSnapshotErrorBody]:
        """Creates a copy of an existing serverless cache’s snapshot. Available for Valkey, Redis OSS and Serverless
        Memcached only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopyServerlessCacheSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCopyServerlessCacheSnapshotRequest | ActionCopyServerlessCacheSnapshotRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=copy_serverless_cache_snapshot_error_mapper,
            request_options=request_options,
        )

    async def copy_snapshot(
        self,
        body: ActionCopySnapshotRequest | ActionCopySnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopySnapshotErrorBody]:
        """Makes a copy of an existing snapshot. This operation is valid for Valkey or Redis OSS only. Users or groups
        that have permissions to use the CopySnapshot operation can create their own Amazon S3 buckets and copy
        snapshots to it. To control access to your snapshots, use an IAM policy to control who has the ability to use
        the CopySnapshot operation. For more information about using IAM to control the use of ElastiCache operations,
        see Exporting Snapshots and Authentication & Access Control. You could receive the following error messages.
        Error Messages Error Message: The S3 bucket %s is outside of the region. Solution: Create an Amazon S3 bucket in
        the same region as your snapshot. For more information, see Step 1: Create an Amazon S3 Bucket in the
        ElastiCache User Guide. Error Message: The S3 bucket %s does not exist. Solution: Create an Amazon S3 bucket in
        the same region as your snapshot. For more information, see Step 1: Create an Amazon S3 Bucket in the
        ElastiCache User Guide. Error Message: The S3 bucket %s is not owned by the authenticated user. Solution: Create
        an Amazon S3 bucket in the same region as your snapshot. For more information, see Step 1: Create an Amazon S3
        Bucke

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopySnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCopySnapshotRequest | ActionCopySnapshotRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=copy_snapshot_error_mapper,
            request_options=request_options,
        )

    async def decrease_node_groups_in_global_replication_group(
        self,
        body: (
            ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest
            | ActionDecreaseNodeGroupsInGlobalReplicationGroupRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DecreaseNodeGroupsInGlobalReplicationGroupErrorBody]:
        """Decreases the number of node groups in a Global datastore

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DecreaseNodeGroupsInGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest
                        | ActionDecreaseNodeGroupsInGlobalReplicationGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=decrease_node_groups_in_global_replication_group_error_mapper,
            request_options=request_options,
        )

    async def decrease_replica_count(
        self,
        body: ActionDecreaseReplicaCountRequest | ActionDecreaseReplicaCountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DecreaseReplicaCountErrorBody]:
        """Dynamically decreases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication
        group or the number of replica nodes in one or more node groups (shards) of a Valkey or Redis OSS (cluster mode
        enabled) replication group. This operation is performed with no cluster down time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DecreaseReplicaCount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDecreaseReplicaCountRequest | ActionDecreaseReplicaCountRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=decrease_replica_count_error_mapper,
            request_options=request_options,
        )

    async def delete_replication_group(
        self,
        body: ActionDeleteReplicationGroupRequest | ActionDeleteReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationGroupErrorBody]:
        """Deletes an existing replication group. By default, this operation deletes the entire replication group,
        including the primary/primaries and all of the read replicas. If the replication group has only one primary, you
        can optionally delete only the read replicas, while retaining the primary by setting RetainPrimaryCluster=true.
        When you receive a successful response from this operation, Amazon ElastiCache immediately begins deleting the
        selected resources; you cannot cancel or revert this operation. CreateSnapshot permission is required to create
        a final snapshot. Without this permission, the API call will fail with an Access Denied exception. This
        operation is valid for Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteReplicationGroupRequest | ActionDeleteReplicationGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_replication_group_error_mapper,
            request_options=request_options,
        )

    async def describe_cache_engine_versions(
        self,
        body: ActionDescribeCacheEngineVersionsRequest | ActionDescribeCacheEngineVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a list of the available cache engines and their versions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCacheEngineVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCacheEngineVersionsRequest | ActionDescribeCacheEngineVersionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_cache_parameters(
        self,
        body: ActionDescribeCacheParametersRequest | ActionDescribeCacheParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCacheParametersErrorBody]:
        """Returns the detailed parameter list for a particular cache parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCacheParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCacheParametersRequest | ActionDescribeCacheParametersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_cache_parameters_error_mapper,
            request_options=request_options,
        )

    async def describe_engine_default_parameters(
        self,
        body: ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEngineDefaultParametersErrorBody]:
        """Returns the default engine and system parameter information for the specified cache engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEngineDefaultParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_engine_default_parameters_error_mapper,
            request_options=request_options,
        )

    async def describe_events(
        self,
        body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventsErrorBody]:
        """Returns events related to clusters, cache security groups, and cache parameter groups. You can obtain events
        specific to a particular cluster, cache security group, or cache parameter group by providing the name as a
        parameter. By default, only the events occurring within the last hour are returned; however, you can retrieve up
        to 14 days' worth of events if necessary.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEvents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeEventsRequest | ActionDescribeEventsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_events_error_mapper,
            request_options=request_options,
        )

    async def describe_reserved_cache_nodes(
        self,
        body: ActionDescribeReservedCacheNodesRequest | ActionDescribeReservedCacheNodesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReservedCacheNodesErrorBody]:
        """Returns information about reserved cache nodes for this account, or about a specified reserved cache node.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeReservedCacheNodes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeReservedCacheNodesRequest | ActionDescribeReservedCacheNodesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_reserved_cache_nodes_error_mapper,
            request_options=request_options,
        )

    async def describe_reserved_cache_nodes_offerings(
        self,
        body: ActionDescribeReservedCacheNodesOfferingsRequest | ActionDescribeReservedCacheNodesOfferingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReservedCacheNodesOfferingsErrorBody]:
        """Lists available reserved cache node offerings.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeReservedCacheNodesOfferings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeReservedCacheNodesOfferingsRequest
                        | ActionDescribeReservedCacheNodesOfferingsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_reserved_cache_nodes_offerings_error_mapper,
            request_options=request_options,
        )

    async def describe_service_updates(
        self,
        body: ActionDescribeServiceUpdatesRequest | ActionDescribeServiceUpdatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServiceUpdatesErrorBody]:
        """Returns details of the service updates

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeServiceUpdates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeServiceUpdatesRequest | ActionDescribeServiceUpdatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_service_updates_error_mapper,
            request_options=request_options,
        )

    async def failover_global_replication_group(
        self,
        body: ActionFailoverGlobalReplicationGroupRequest | ActionFailoverGlobalReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, FailoverGlobalReplicationGroupErrorBody]:
        """Used to failover the primary region to a secondary region. The secondary region will become primary, and all
        other clusters will become secondary.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=FailoverGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionFailoverGlobalReplicationGroupRequest | ActionFailoverGlobalReplicationGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=failover_global_replication_group_error_mapper,
            request_options=request_options,
        )

    async def increase_node_groups_in_global_replication_group(
        self,
        body: (
            ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest
            | ActionIncreaseNodeGroupsInGlobalReplicationGroupRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IncreaseNodeGroupsInGlobalReplicationGroupErrorBody]:
        """Increase the number of node groups in the Global datastore

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=IncreaseNodeGroupsInGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest
                        | ActionIncreaseNodeGroupsInGlobalReplicationGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=increase_node_groups_in_global_replication_group_error_mapper,
            request_options=request_options,
        )

    async def increase_replica_count(
        self,
        body: ActionIncreaseReplicaCountRequest | ActionIncreaseReplicaCountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IncreaseReplicaCountErrorBody]:
        """Dynamically increases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication
        group or the number of replica nodes in one or more node groups (shards) of a Valkey or Redis OSS (cluster mode
        enabled) replication group. This operation is performed with no cluster down time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=IncreaseReplicaCount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionIncreaseReplicaCountRequest | ActionIncreaseReplicaCountRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=increase_replica_count_error_mapper,
            request_options=request_options,
        )

    async def list_allowed_node_type_modifications(
        self,
        body: ActionListAllowedNodeTypeModificationsRequest | ActionListAllowedNodeTypeModificationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAllowedNodeTypeModificationsErrorBody]:
        """Lists all available node types that you can scale with your cluster's replication group's current node type.
        When you use the ModifyCacheCluster or ModifyReplicationGroup operations to scale your cluster or replication
        group, the value of the CacheNodeType parameter must be one of the node types returned by this operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListAllowedNodeTypeModifications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionListAllowedNodeTypeModificationsRequest | ActionListAllowedNodeTypeModificationsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_allowed_node_type_modifications_error_mapper,
            request_options=request_options,
        )

    async def modify_cache_cluster(
        self,
        body: ActionModifyCacheClusterRequest | ActionModifyCacheClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyCacheClusterErrorBody]:
        """Modifies the settings for a cluster. You can use this operation to change one or more cluster configuration
        parameters by specifying the parameters and the new values.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyCacheCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyCacheClusterRequest | ActionModifyCacheClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_cache_cluster_error_mapper,
            request_options=request_options,
        )

    async def modify_replication_group(
        self,
        body: ActionModifyReplicationGroupRequest | ActionModifyReplicationGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationGroupErrorBody]:
        """Modifies the settings for a replication group. This is limited to Valkey and Redis OSS 7 and above. Scaling
        for Valkey or Redis OSS (cluster mode enabled) in the ElastiCache User Guide
        ModifyReplicationGroupShardConfiguration in the ElastiCache API Reference This operation is valid for Valkey or
        Redis OSS only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyReplicationGroupRequest | ActionModifyReplicationGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_replication_group_error_mapper,
            request_options=request_options,
        )

    async def modify_replication_group_shard_configuration(
        self,
        body: (
            ActionModifyReplicationGroupShardConfigurationRequest
            | ActionModifyReplicationGroupShardConfigurationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationGroupShardConfigurationErrorBody]:
        """Modifies a replication group's shards (node groups) by allowing you to add shards, remove shards, or
        rebalance the keyspaces among existing shards.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyReplicationGroupShardConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyReplicationGroupShardConfigurationRequest
                        | ActionModifyReplicationGroupShardConfigurationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_replication_group_shard_configuration_error_mapper,
            request_options=request_options,
        )

    async def prepare_migration(
        self,
        body: ActionPrepareMigrationRequest | ActionPrepareMigrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PrepareMigrationErrorBody]:
        """Prepares the serverless cache for data migration by validating the configuration and setting up the migration
        resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PrepareMigration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPrepareMigrationRequest | ActionPrepareMigrationRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=prepare_migration_error_mapper,
            request_options=request_options,
        )

    async def purchase_reserved_cache_nodes_offering(
        self,
        body: ActionPurchaseReservedCacheNodesOfferingRequest | ActionPurchaseReservedCacheNodesOfferingRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PurchaseReservedCacheNodesOfferingErrorBody]:
        """Allows you to purchase a reserved cache node offering. Reserved nodes are not eligible for cancellation and
        are non-refundable. For more information, see Managing Costs with Reserved Nodes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PurchaseReservedCacheNodesOffering"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionPurchaseReservedCacheNodesOfferingRequest
                        | ActionPurchaseReservedCacheNodesOfferingRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=purchase_reserved_cache_nodes_offering_error_mapper,
            request_options=request_options,
        )

    async def rebalance_slots_in_global_replication_group(
        self,
        body: (
            ActionRebalanceSlotsInGlobalReplicationGroupRequest
            | ActionRebalanceSlotsInGlobalReplicationGroupRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebalanceSlotsInGlobalReplicationGroupErrorBody]:
        """Redistribute slots to ensure uniform distribution across existing shards in the cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RebalanceSlotsInGlobalReplicationGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRebalanceSlotsInGlobalReplicationGroupRequest
                        | ActionRebalanceSlotsInGlobalReplicationGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=rebalance_slots_in_global_replication_group_error_mapper,
            request_options=request_options,
        )

    async def reboot_cache_cluster(
        self,
        body: ActionRebootCacheClusterRequest | ActionRebootCacheClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootCacheClusterErrorBody]:
        """Reboots some, or all, of the cache nodes within a provisioned cluster. This operation applies any modified
        cache parameter groups to the cluster. The reboot operation takes place as soon as possible, and results in a
        momentary outage to the cluster. During the reboot, the cluster status is set to REBOOTING. The reboot causes
        the contents of the cache (for each cache node being rebooted) to be lost. When the reboot is complete, a
        cluster event is created. Rebooting a cluster is currently supported on Memcached, Valkey and Redis OSS (cluster
        mode disabled) clusters. Rebooting is not supported on Valkey or Redis OSS (cluster mode enabled) clusters. If
        you make changes to parameters that require a Valkey or Redis OSS (cluster mode enabled) cluster reboot for the
        changes to be applied, see Rebooting a Cluster for an alternate process.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RebootCacheCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRebootCacheClusterRequest | ActionRebootCacheClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reboot_cache_cluster_error_mapper,
            request_options=request_options,
        )

    async def revoke_cache_security_group_ingress(
        self,
        body: ActionRevokeCacheSecurityGroupIngressRequest | ActionRevokeCacheSecurityGroupIngressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RevokeCacheSecurityGroupIngressErrorBody]:
        """Revokes ingress from a cache security group. Use this operation to disallow access from an Amazon EC2
        security group that had been previously authorized.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RevokeCacheSecurityGroupIngress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRevokeCacheSecurityGroupIngressRequest | ActionRevokeCacheSecurityGroupIngressRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=revoke_cache_security_group_ingress_error_mapper,
            request_options=request_options,
        )

    async def test_failover(
        self,
        body: ActionTestFailoverRequest | ActionTestFailoverRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TestFailoverErrorBody]:
        """Represents the input of a TestFailover operation which tests automatic failover on a specified node group
        (called shard in the console) in a replication group (called cluster in the console). This API is designed for
        testing the behavior of your application in case of ElastiCache failover. It is not designed to be an
        operational tool for initiating a failover to overcome a problem you may have with the cluster. Moreover, in
        certain conditions such as large-scale operational events, Amazon may block this API. Note the following A
        customer can use this operation to test automatic failover on up to 15 shards (called node groups in the
        ElastiCache API and Amazon CLI) in any rolling 24-hour period. If calling this operation on shards in different
        clusters (called replication groups in the API and CLI), the calls can be made concurrently. If calling this
        operation multiple times on different shards in the same Valkey or Redis OSS (cluster mode enabled) replication
        group, the first node replacement must complete before a subsequent call can be made. To determine whether the
        node replacement is complete you can check Events using the Amazon ElastiCache console, the Amazon CLI, or the
        Elast

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TestFailover"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTestFailoverRequest | ActionTestFailoverRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=test_failover_error_mapper,
            request_options=request_options,
        )
