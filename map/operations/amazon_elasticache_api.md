<!-- Generated file — do not edit; regenerated with the SDK. -->

# AmazonElasticacheApi — operations

Accessor: `client.amazon_elasticache_api` · Source: `amazon_elasticache/apis/amazon_elasticache_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.amazon_elasticache_api.create_cache_cluster

- **Route**: `POST /?Action=CreateCacheCluster`
- **Auth**: `sigv4`
- **Signature**: `def create_cache_cluster(body: ActionCreateCacheClusterRequest | ActionCreateCacheClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCacheClusterErrorBody]`
- **Error**: `CreateCacheClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateCacheClusterRequest` | `amazon_elasticache/models/action_create_cache_cluster_request.py` |
| `ActionCreateCacheClusterRequestDict` | `amazon_elasticache/models/action_create_cache_cluster_request.py` |
| `CreateCacheClusterErrorBody` | `amazon_elasticache/errors/create_cache_cluster_error.py` |

### client.amazon_elasticache_api.create_replication_group

- **Route**: `POST /?Action=CreateReplicationGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_replication_group(body: ActionCreateReplicationGroupRequest | ActionCreateReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateReplicationGroupErrorBody]`
- **Error**: `CreateReplicationGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateReplicationGroupRequest` | `amazon_elasticache/models/action_create_replication_group_request.py` |
| `ActionCreateReplicationGroupRequestDict` | `amazon_elasticache/models/action_create_replication_group_request.py` |
| `CreateReplicationGroupErrorBody` | `amazon_elasticache/errors/create_replication_group_error.py` |

### client.amazon_elasticache_api.delete_cache_cluster

- **Route**: `POST /?Action=DeleteCacheCluster`
- **Auth**: `sigv4`
- **Signature**: `def delete_cache_cluster(body: ActionDeleteCacheClusterRequest | ActionDeleteCacheClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCacheClusterErrorBody]`
- **Error**: `DeleteCacheClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteCacheClusterRequest` | `amazon_elasticache/models/action_delete_cache_cluster_request.py` |
| `ActionDeleteCacheClusterRequestDict` | `amazon_elasticache/models/action_delete_cache_cluster_request.py` |
| `DeleteCacheClusterErrorBody` | `amazon_elasticache/errors/delete_cache_cluster_error.py` |

### client.amazon_elasticache_api.describe_cache_clusters

- **Route**: `POST /?Action=DescribeCacheClusters`
- **Auth**: `sigv4`
- **Signature**: `def describe_cache_clusters(body: ActionDescribeCacheClustersRequest | ActionDescribeCacheClustersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCacheClustersErrorBody]`
- **Error**: `DescribeCacheClustersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeCacheClustersRequest` | `amazon_elasticache/models/action_describe_cache_clusters_request.py` |
| `ActionDescribeCacheClustersRequestDict` | `amazon_elasticache/models/action_describe_cache_clusters_request.py` |
| `DescribeCacheClustersErrorBody` | `amazon_elasticache/errors/describe_cache_clusters_error.py` |

### client.amazon_elasticache_api.describe_replication_groups

- **Route**: `POST /?Action=DescribeReplicationGroups`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_groups(body: ActionDescribeReplicationGroupsRequest | ActionDescribeReplicationGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationGroupsErrorBody]`
- **Error**: `DescribeReplicationGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeReplicationGroupsRequest` | `amazon_elasticache/models/action_describe_replication_groups_request.py` |
| `ActionDescribeReplicationGroupsRequestDict` | `amazon_elasticache/models/action_describe_replication_groups_request.py` |
| `DescribeReplicationGroupsErrorBody` | `amazon_elasticache/errors/describe_replication_groups_error.py` |

