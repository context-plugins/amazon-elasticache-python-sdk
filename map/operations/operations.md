<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_elasticache/apis/operations.py` · 27 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.authorize_cache_security_group_ingress

- **Route**: `POST /?Action=AuthorizeCacheSecurityGroupIngress`
- **Auth**: `sigv4`
- **Signature**: `def authorize_cache_security_group_ingress(body: ActionAuthorizeCacheSecurityGroupIngressRequest | ActionAuthorizeCacheSecurityGroupIngressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AuthorizeCacheSecurityGroupIngressErrorBody]`
- **Error**: `AuthorizeCacheSecurityGroupIngressErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAuthorizeCacheSecurityGroupIngressRequest` | `amazon_elasticache/models/action_authorize_cache_security_group_ingress_request.py` |
| `ActionAuthorizeCacheSecurityGroupIngressRequestDict` | `amazon_elasticache/models/action_authorize_cache_security_group_ingress_request.py` |
| `AuthorizeCacheSecurityGroupIngressErrorBody` | `amazon_elasticache/errors/authorize_cache_security_group_ingress_error.py` |

### client.operations.complete_migration

- **Route**: `POST /?Action=CompleteMigration`
- **Auth**: `sigv4`
- **Signature**: `def complete_migration(body: ActionCompleteMigrationRequest | ActionCompleteMigrationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CompleteMigrationErrorBody]`
- **Error**: `CompleteMigrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCompleteMigrationRequest` | `amazon_elasticache/models/action_complete_migration_request.py` |
| `ActionCompleteMigrationRequestDict` | `amazon_elasticache/models/action_complete_migration_request.py` |
| `CompleteMigrationErrorBody` | `amazon_elasticache/errors/complete_migration_error.py` |

### client.operations.copy_serverless_cache_snapshot

- **Route**: `POST /?Action=CopyServerlessCacheSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def copy_serverless_cache_snapshot(body: ActionCopyServerlessCacheSnapshotRequest | ActionCopyServerlessCacheSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CopyServerlessCacheSnapshotErrorBody]`
- **Error**: `CopyServerlessCacheSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCopyServerlessCacheSnapshotRequest` | `amazon_elasticache/models/action_copy_serverless_cache_snapshot_request.py` |
| `ActionCopyServerlessCacheSnapshotRequestDict` | `amazon_elasticache/models/action_copy_serverless_cache_snapshot_request.py` |
| `CopyServerlessCacheSnapshotErrorBody` | `amazon_elasticache/errors/copy_serverless_cache_snapshot_error.py` |

### client.operations.copy_snapshot

- **Route**: `POST /?Action=CopySnapshot`
- **Auth**: `sigv4`
- **Signature**: `def copy_snapshot(body: ActionCopySnapshotRequest | ActionCopySnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CopySnapshotErrorBody]`
- **Error**: `CopySnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCopySnapshotRequest` | `amazon_elasticache/models/action_copy_snapshot_request.py` |
| `ActionCopySnapshotRequestDict` | `amazon_elasticache/models/action_copy_snapshot_request.py` |
| `CopySnapshotErrorBody` | `amazon_elasticache/errors/copy_snapshot_error.py` |

### client.operations.decrease_node_groups_in_global_replication_group

- **Route**: `POST /?Action=DecreaseNodeGroupsInGlobalReplicationGroup`
- **Auth**: `sigv4`
- **Signature**: `def decrease_node_groups_in_global_replication_group(body: ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest | ActionDecreaseNodeGroupsInGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DecreaseNodeGroupsInGlobalReplicationGroupErrorBody]`
- **Error**: `DecreaseNodeGroupsInGlobalReplicationGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest` | `amazon_elasticache/models/action_decrease_node_groups_in_global_replication_group_request.py` |
| `ActionDecreaseNodeGroupsInGlobalReplicationGroupRequestDict` | `amazon_elasticache/models/action_decrease_node_groups_in_global_replication_group_request.py` |
| `DecreaseNodeGroupsInGlobalReplicationGroupErrorBody` | `amazon_elasticache/errors/decrease_node_groups_in_global_replication_group_error.py` |

### client.operations.decrease_replica_count

- **Route**: `POST /?Action=DecreaseReplicaCount`
- **Auth**: `sigv4`
- **Signature**: `def decrease_replica_count(body: ActionDecreaseReplicaCountRequest | ActionDecreaseReplicaCountRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DecreaseReplicaCountErrorBody]`
- **Error**: `DecreaseReplicaCountErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDecreaseReplicaCountRequest` | `amazon_elasticache/models/action_decrease_replica_count_request.py` |
| `ActionDecreaseReplicaCountRequestDict` | `amazon_elasticache/models/action_decrease_replica_count_request.py` |
| `DecreaseReplicaCountErrorBody` | `amazon_elasticache/errors/decrease_replica_count_error.py` |

### client.operations.delete_replication_group

- **Route**: `POST /?Action=DeleteReplicationGroup`
- **Auth**: `sigv4`
- **Signature**: `def delete_replication_group(body: ActionDeleteReplicationGroupRequest | ActionDeleteReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteReplicationGroupErrorBody]`
- **Error**: `DeleteReplicationGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteReplicationGroupRequest` | `amazon_elasticache/models/action_delete_replication_group_request.py` |
| `ActionDeleteReplicationGroupRequestDict` | `amazon_elasticache/models/action_delete_replication_group_request.py` |
| `DeleteReplicationGroupErrorBody` | `amazon_elasticache/errors/delete_replication_group_error.py` |

### client.operations.describe_cache_engine_versions

- **Route**: `POST /?Action=DescribeCacheEngineVersions`
- **Auth**: `sigv4`
- **Signature**: `def describe_cache_engine_versions(body: ActionDescribeCacheEngineVersionsRequest | ActionDescribeCacheEngineVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCacheEngineVersionsRequest` | `amazon_elasticache/models/action_describe_cache_engine_versions_request.py` |
| `ActionDescribeCacheEngineVersionsRequestDict` | `amazon_elasticache/models/action_describe_cache_engine_versions_request.py` |

### client.operations.describe_cache_parameters

- **Route**: `POST /?Action=DescribeCacheParameters`
- **Auth**: `sigv4`
- **Signature**: `def describe_cache_parameters(body: ActionDescribeCacheParametersRequest | ActionDescribeCacheParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCacheParametersErrorBody]`
- **Error**: `DescribeCacheParametersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeCacheParametersRequest` | `amazon_elasticache/models/action_describe_cache_parameters_request.py` |
| `ActionDescribeCacheParametersRequestDict` | `amazon_elasticache/models/action_describe_cache_parameters_request.py` |
| `DescribeCacheParametersErrorBody` | `amazon_elasticache/errors/describe_cache_parameters_error.py` |

### client.operations.describe_engine_default_parameters

- **Route**: `POST /?Action=DescribeEngineDefaultParameters`
- **Auth**: `sigv4`
- **Signature**: `def describe_engine_default_parameters(body: ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEngineDefaultParametersErrorBody]`
- **Error**: `DescribeEngineDefaultParametersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeEngineDefaultParametersRequest` | `amazon_elasticache/models/action_describe_engine_default_parameters_request.py` |
| `ActionDescribeEngineDefaultParametersRequestDict` | `amazon_elasticache/models/action_describe_engine_default_parameters_request.py` |
| `DescribeEngineDefaultParametersErrorBody` | `amazon_elasticache/errors/describe_engine_default_parameters_error.py` |

### client.operations.describe_events

- **Route**: `POST /?Action=DescribeEvents`
- **Auth**: `sigv4`
- **Signature**: `def describe_events(body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventsErrorBody]`
- **Error**: `DescribeEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeEventsRequest` | `amazon_elasticache/models/action_describe_events_request.py` |
| `ActionDescribeEventsRequestDict` | `amazon_elasticache/models/action_describe_events_request.py` |
| `DescribeEventsErrorBody` | `amazon_elasticache/errors/describe_events_error.py` |

### client.operations.describe_reserved_cache_nodes

- **Route**: `POST /?Action=DescribeReservedCacheNodes`
- **Auth**: `sigv4`
- **Signature**: `def describe_reserved_cache_nodes(body: ActionDescribeReservedCacheNodesRequest | ActionDescribeReservedCacheNodesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReservedCacheNodesErrorBody]`
- **Error**: `DescribeReservedCacheNodesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeReservedCacheNodesRequest` | `amazon_elasticache/models/action_describe_reserved_cache_nodes_request.py` |
| `ActionDescribeReservedCacheNodesRequestDict` | `amazon_elasticache/models/action_describe_reserved_cache_nodes_request.py` |
| `DescribeReservedCacheNodesErrorBody` | `amazon_elasticache/errors/describe_reserved_cache_nodes_error.py` |

### client.operations.describe_reserved_cache_nodes_offerings

- **Route**: `POST /?Action=DescribeReservedCacheNodesOfferings`
- **Auth**: `sigv4`
- **Signature**: `def describe_reserved_cache_nodes_offerings(body: ActionDescribeReservedCacheNodesOfferingsRequest | ActionDescribeReservedCacheNodesOfferingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReservedCacheNodesOfferingsErrorBody]`
- **Error**: `DescribeReservedCacheNodesOfferingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeReservedCacheNodesOfferingsRequest` | `amazon_elasticache/models/action_describe_reserved_cache_nodes_offerings_request.py` |
| `ActionDescribeReservedCacheNodesOfferingsRequestDict` | `amazon_elasticache/models/action_describe_reserved_cache_nodes_offerings_request.py` |
| `DescribeReservedCacheNodesOfferingsErrorBody` | `amazon_elasticache/errors/describe_reserved_cache_nodes_offerings_error.py` |

### client.operations.describe_service_updates

- **Route**: `POST /?Action=DescribeServiceUpdates`
- **Auth**: `sigv4`
- **Signature**: `def describe_service_updates(body: ActionDescribeServiceUpdatesRequest | ActionDescribeServiceUpdatesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeServiceUpdatesErrorBody]`
- **Error**: `DescribeServiceUpdatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeServiceUpdatesRequest` | `amazon_elasticache/models/action_describe_service_updates_request.py` |
| `ActionDescribeServiceUpdatesRequestDict` | `amazon_elasticache/models/action_describe_service_updates_request.py` |
| `DescribeServiceUpdatesErrorBody` | `amazon_elasticache/errors/describe_service_updates_error.py` |

### client.operations.failover_global_replication_group

- **Route**: `POST /?Action=FailoverGlobalReplicationGroup`
- **Auth**: `sigv4`
- **Signature**: `def failover_global_replication_group(body: ActionFailoverGlobalReplicationGroupRequest | ActionFailoverGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, FailoverGlobalReplicationGroupErrorBody]`
- **Error**: `FailoverGlobalReplicationGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionFailoverGlobalReplicationGroupRequest` | `amazon_elasticache/models/action_failover_global_replication_group_request.py` |
| `ActionFailoverGlobalReplicationGroupRequestDict` | `amazon_elasticache/models/action_failover_global_replication_group_request.py` |
| `FailoverGlobalReplicationGroupErrorBody` | `amazon_elasticache/errors/failover_global_replication_group_error.py` |

### client.operations.increase_node_groups_in_global_replication_group

- **Route**: `POST /?Action=IncreaseNodeGroupsInGlobalReplicationGroup`
- **Auth**: `sigv4`
- **Signature**: `def increase_node_groups_in_global_replication_group(body: ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest | ActionIncreaseNodeGroupsInGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, IncreaseNodeGroupsInGlobalReplicationGroupErrorBody]`
- **Error**: `IncreaseNodeGroupsInGlobalReplicationGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest` | `amazon_elasticache/models/action_increase_node_groups_in_global_replication_group_request.py` |
| `ActionIncreaseNodeGroupsInGlobalReplicationGroupRequestDict` | `amazon_elasticache/models/action_increase_node_groups_in_global_replication_group_request.py` |
| `IncreaseNodeGroupsInGlobalReplicationGroupErrorBody` | `amazon_elasticache/errors/increase_node_groups_in_global_replication_group_error.py` |

### client.operations.increase_replica_count

- **Route**: `POST /?Action=IncreaseReplicaCount`
- **Auth**: `sigv4`
- **Signature**: `def increase_replica_count(body: ActionIncreaseReplicaCountRequest | ActionIncreaseReplicaCountRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, IncreaseReplicaCountErrorBody]`
- **Error**: `IncreaseReplicaCountErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionIncreaseReplicaCountRequest` | `amazon_elasticache/models/action_increase_replica_count_request.py` |
| `ActionIncreaseReplicaCountRequestDict` | `amazon_elasticache/models/action_increase_replica_count_request.py` |
| `IncreaseReplicaCountErrorBody` | `amazon_elasticache/errors/increase_replica_count_error.py` |

### client.operations.list_allowed_node_type_modifications

- **Route**: `POST /?Action=ListAllowedNodeTypeModifications`
- **Auth**: `sigv4`
- **Signature**: `def list_allowed_node_type_modifications(body: ActionListAllowedNodeTypeModificationsRequest | ActionListAllowedNodeTypeModificationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAllowedNodeTypeModificationsErrorBody]`
- **Error**: `ListAllowedNodeTypeModificationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListAllowedNodeTypeModificationsRequest` | `amazon_elasticache/models/action_list_allowed_node_type_modifications_request.py` |
| `ActionListAllowedNodeTypeModificationsRequestDict` | `amazon_elasticache/models/action_list_allowed_node_type_modifications_request.py` |
| `ListAllowedNodeTypeModificationsErrorBody` | `amazon_elasticache/errors/list_allowed_node_type_modifications_error.py` |

### client.operations.modify_cache_cluster

- **Route**: `POST /?Action=ModifyCacheCluster`
- **Auth**: `sigv4`
- **Signature**: `def modify_cache_cluster(body: ActionModifyCacheClusterRequest | ActionModifyCacheClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyCacheClusterErrorBody]`
- **Error**: `ModifyCacheClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyCacheClusterRequest` | `amazon_elasticache/models/action_modify_cache_cluster_request.py` |
| `ActionModifyCacheClusterRequestDict` | `amazon_elasticache/models/action_modify_cache_cluster_request.py` |
| `ModifyCacheClusterErrorBody` | `amazon_elasticache/errors/modify_cache_cluster_error.py` |

### client.operations.modify_replication_group

- **Route**: `POST /?Action=ModifyReplicationGroup`
- **Auth**: `sigv4`
- **Signature**: `def modify_replication_group(body: ActionModifyReplicationGroupRequest | ActionModifyReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyReplicationGroupErrorBody]`
- **Error**: `ModifyReplicationGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyReplicationGroupRequest` | `amazon_elasticache/models/action_modify_replication_group_request.py` |
| `ActionModifyReplicationGroupRequestDict` | `amazon_elasticache/models/action_modify_replication_group_request.py` |
| `ModifyReplicationGroupErrorBody` | `amazon_elasticache/errors/modify_replication_group_error.py` |

### client.operations.modify_replication_group_shard_configuration

- **Route**: `POST /?Action=ModifyReplicationGroupShardConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def modify_replication_group_shard_configuration(body: ActionModifyReplicationGroupShardConfigurationRequest | ActionModifyReplicationGroupShardConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyReplicationGroupShardConfigurationErrorBody]`
- **Error**: `ModifyReplicationGroupShardConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyReplicationGroupShardConfigurationRequest` | `amazon_elasticache/models/action_modify_replication_group_shard_configuration_request.py` |
| `ActionModifyReplicationGroupShardConfigurationRequestDict` | `amazon_elasticache/models/action_modify_replication_group_shard_configuration_request.py` |
| `ModifyReplicationGroupShardConfigurationErrorBody` | `amazon_elasticache/errors/modify_replication_group_shard_configuration_error.py` |

### client.operations.prepare_migration

- **Route**: `POST /?Action=PrepareMigration`
- **Auth**: `sigv4`
- **Signature**: `def prepare_migration(body: ActionPrepareMigrationRequest | ActionPrepareMigrationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PrepareMigrationErrorBody]`
- **Error**: `PrepareMigrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPrepareMigrationRequest` | `amazon_elasticache/models/action_prepare_migration_request.py` |
| `ActionPrepareMigrationRequestDict` | `amazon_elasticache/models/action_prepare_migration_request.py` |
| `PrepareMigrationErrorBody` | `amazon_elasticache/errors/prepare_migration_error.py` |

### client.operations.purchase_reserved_cache_nodes_offering

- **Route**: `POST /?Action=PurchaseReservedCacheNodesOffering`
- **Auth**: `sigv4`
- **Signature**: `def purchase_reserved_cache_nodes_offering(body: ActionPurchaseReservedCacheNodesOfferingRequest | ActionPurchaseReservedCacheNodesOfferingRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PurchaseReservedCacheNodesOfferingErrorBody]`
- **Error**: `PurchaseReservedCacheNodesOfferingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPurchaseReservedCacheNodesOfferingRequest` | `amazon_elasticache/models/action_purchase_reserved_cache_nodes_offering_request.py` |
| `ActionPurchaseReservedCacheNodesOfferingRequestDict` | `amazon_elasticache/models/action_purchase_reserved_cache_nodes_offering_request.py` |
| `PurchaseReservedCacheNodesOfferingErrorBody` | `amazon_elasticache/errors/purchase_reserved_cache_nodes_offering_error.py` |

### client.operations.rebalance_slots_in_global_replication_group

- **Route**: `POST /?Action=RebalanceSlotsInGlobalReplicationGroup`
- **Auth**: `sigv4`
- **Signature**: `def rebalance_slots_in_global_replication_group(body: ActionRebalanceSlotsInGlobalReplicationGroupRequest | ActionRebalanceSlotsInGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RebalanceSlotsInGlobalReplicationGroupErrorBody]`
- **Error**: `RebalanceSlotsInGlobalReplicationGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRebalanceSlotsInGlobalReplicationGroupRequest` | `amazon_elasticache/models/action_rebalance_slots_in_global_replication_group_request.py` |
| `ActionRebalanceSlotsInGlobalReplicationGroupRequestDict` | `amazon_elasticache/models/action_rebalance_slots_in_global_replication_group_request.py` |
| `RebalanceSlotsInGlobalReplicationGroupErrorBody` | `amazon_elasticache/errors/rebalance_slots_in_global_replication_group_error.py` |

### client.operations.reboot_cache_cluster

- **Route**: `POST /?Action=RebootCacheCluster`
- **Auth**: `sigv4`
- **Signature**: `def reboot_cache_cluster(body: ActionRebootCacheClusterRequest | ActionRebootCacheClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RebootCacheClusterErrorBody]`
- **Error**: `RebootCacheClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRebootCacheClusterRequest` | `amazon_elasticache/models/action_reboot_cache_cluster_request.py` |
| `ActionRebootCacheClusterRequestDict` | `amazon_elasticache/models/action_reboot_cache_cluster_request.py` |
| `RebootCacheClusterErrorBody` | `amazon_elasticache/errors/reboot_cache_cluster_error.py` |

### client.operations.revoke_cache_security_group_ingress

- **Route**: `POST /?Action=RevokeCacheSecurityGroupIngress`
- **Auth**: `sigv4`
- **Signature**: `def revoke_cache_security_group_ingress(body: ActionRevokeCacheSecurityGroupIngressRequest | ActionRevokeCacheSecurityGroupIngressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RevokeCacheSecurityGroupIngressErrorBody]`
- **Error**: `RevokeCacheSecurityGroupIngressErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRevokeCacheSecurityGroupIngressRequest` | `amazon_elasticache/models/action_revoke_cache_security_group_ingress_request.py` |
| `ActionRevokeCacheSecurityGroupIngressRequestDict` | `amazon_elasticache/models/action_revoke_cache_security_group_ingress_request.py` |
| `RevokeCacheSecurityGroupIngressErrorBody` | `amazon_elasticache/errors/revoke_cache_security_group_ingress_error.py` |

### client.operations.test_failover

- **Route**: `POST /?Action=TestFailover`
- **Auth**: `sigv4`
- **Signature**: `def test_failover(body: ActionTestFailoverRequest | ActionTestFailoverRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TestFailoverErrorBody]`
- **Error**: `TestFailoverErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionTestFailoverRequest` | `amazon_elasticache/models/action_test_failover_request.py` |
| `ActionTestFailoverRequestDict` | `amazon_elasticache/models/action_test_failover_request.py` |
| `TestFailoverErrorBody` | `amazon_elasticache/errors/test_failover_error.py` |

