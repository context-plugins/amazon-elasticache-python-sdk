# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonElasticacheClient](amazon_elasticache/client.py)

## AmazonElasticacheApi

> Source: [AmazonElasticacheApi](amazon_elasticache/apis/amazon_elasticache_api.py)

<details>
<summary><code>def create_cache_cluster(body: ActionCreateCacheClusterRequest | ActionCreateCacheClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCacheClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a cluster. All nodes in the cluster run the same protocol-compliant cache engine software, either Memcached, Valkey or Redis OSS. This operation is not supported for Valkey or Redis OSS (cluster mode enabled) clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_elasticache_api.with_raw_response.create_cache_cluster(
    ActionCreateCacheClusterRequest(cache_cluster_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCacheClusterErrorBody
```

**Async**

```python
result = await async_client.amazon_elasticache_api.with_raw_response.create_cache_cluster(
    ActionCreateCacheClusterRequest(cache_cluster_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCacheClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateCacheClusterRequest](amazon_elasticache/models/action_create_cache_cluster_request.py) \| [ActionCreateCacheClusterRequestDict](amazon_elasticache/models/action_create_cache_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CreateCacheClusterErrorBody](amazon_elasticache/errors/create_cache_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCacheClusterErrorBody](amazon_elasticache/errors/create_cache_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_replication_group(body: ActionCreateReplicationGroupRequest | ActionCreateReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateReplicationGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Valkey or Redis OSS (cluster mode disabled) or a Valkey or Redis OSS (cluster mode enabled) replication group. This API can be used to create a standalone regional replication group or a secondary replication group associated with a Global datastore. A Valkey or Redis OSS (cluster mode disabled) replication group is a collection of nodes, where one of the nodes is a read/write primary and the others are read-only replicas. Writes to the primary are asynchronously propagated to the replicas. A Valkey or Redis OSS cluster-mode enabled cluster is comprised of from 1 to 90 shards (API/CLI: node groups). Each shard has a primary node and up to 5 read-only replica nodes. The configuration can range from 90 shards and 0 replicas to 15 shards and 5 replicas, which is the maximum number or replicas allowed. The node or shard limit can be increased to a maximum of 500 per cluster if the Valkey or Redis OSS engine version is 5.0.6 or higher. For example, you can choose to configure a 500 node cluster that ranges between 83 shards (one primary and 5 replicas per shard) and 500 shards (single primary and no replicas). Make sure there are enough available IP addresses to accommodate th

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_elasticache_api.with_raw_response.create_replication_group(
    ActionCreateReplicationGroupRequest(
        replication_group_id="some example string", replication_group_description="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_elasticache_api.with_raw_response.create_replication_group(
    ActionCreateReplicationGroupRequest(
        replication_group_id="some example string", replication_group_description="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateReplicationGroupRequest](amazon_elasticache/models/action_create_replication_group_request.py) \| [ActionCreateReplicationGroupRequestDict](amazon_elasticache/models/action_create_replication_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CreateReplicationGroupErrorBody](amazon_elasticache/errors/create_replication_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateReplicationGroupErrorBody](amazon_elasticache/errors/create_replication_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_cache_cluster(body: ActionDeleteCacheClusterRequest | ActionDeleteCacheClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCacheClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a previously provisioned cluster. DeleteCacheCluster deletes all associated cache nodes, node endpoints and the cluster itself. When you receive a successful response from this operation, Amazon ElastiCache immediately begins deleting the cluster; you cannot cancel or revert this operation. This operation is not valid for: Valkey or Redis OSS (cluster mode enabled) clusters Valkey or Redis OSS (cluster mode disabled) clusters A cluster that is the last read replica of a replication group A cluster that is the primary node of a replication group A node group (shard) that has Multi-AZ mode enabled A cluster from a Valkey or Redis OSS (cluster mode enabled) replication group A cluster that is not in the available state

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_elasticache_api.with_raw_response.delete_cache_cluster(
    ActionDeleteCacheClusterRequest(cache_cluster_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCacheClusterErrorBody
```

**Async**

```python
result = await async_client.amazon_elasticache_api.with_raw_response.delete_cache_cluster(
    ActionDeleteCacheClusterRequest(cache_cluster_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCacheClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteCacheClusterRequest](amazon_elasticache/models/action_delete_cache_cluster_request.py) \| [ActionDeleteCacheClusterRequestDict](amazon_elasticache/models/action_delete_cache_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DeleteCacheClusterErrorBody](amazon_elasticache/errors/delete_cache_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCacheClusterErrorBody](amazon_elasticache/errors/delete_cache_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_cache_clusters(body: ActionDescribeCacheClustersRequest | ActionDescribeCacheClustersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCacheClustersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all provisioned clusters if no cluster identifier is specified, or about a specific cache cluster if a cluster identifier is supplied. By default, abbreviated information about the clusters is returned. You can use the optional ShowCacheNodeInfo flag to retrieve detailed information about the cache nodes associated with the clusters. These details include the DNS address and port for the cache node endpoint. If the cluster is in the creating state, only cluster-level information is displayed until all of the nodes are successfully provisioned. If the cluster is in the deleting state, only cluster-level information is displayed. If cache nodes are currently being added to the cluster, node endpoint information and creation time for the additional nodes are not displayed until they are completely provisioned. When the cluster state is available, the cluster is ready for use. If cache nodes are currently being removed from the cluster, no endpoint information for the removed nodes is displayed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_elasticache_api.with_raw_response.describe_cache_clusters(ActionDescribeCacheClustersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCacheClustersErrorBody
```

**Async**

```python
result = await async_client.amazon_elasticache_api.with_raw_response.describe_cache_clusters(
    ActionDescribeCacheClustersRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCacheClustersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeCacheClustersRequest](amazon_elasticache/models/action_describe_cache_clusters_request.py) \| [ActionDescribeCacheClustersRequestDict](amazon_elasticache/models/action_describe_cache_clusters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeCacheClustersErrorBody](amazon_elasticache/errors/describe_cache_clusters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCacheClustersErrorBody](amazon_elasticache/errors/describe_cache_clusters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_groups(body: ActionDescribeReplicationGroupsRequest | ActionDescribeReplicationGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a particular replication group. If no identifier is specified, DescribeReplicationGroups returns information about all replication groups. This operation is valid for Valkey or Redis OSS only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_elasticache_api.with_raw_response.describe_replication_groups(
    ActionDescribeReplicationGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationGroupsErrorBody
```

**Async**

```python
result = await async_client.amazon_elasticache_api.with_raw_response.describe_replication_groups(
    ActionDescribeReplicationGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeReplicationGroupsRequest](amazon_elasticache/models/action_describe_replication_groups_request.py) \| [ActionDescribeReplicationGroupsRequestDict](amazon_elasticache/models/action_describe_replication_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeReplicationGroupsErrorBody](amazon_elasticache/errors/describe_replication_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationGroupsErrorBody](amazon_elasticache/errors/describe_replication_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CacheParameterGroupApi

> Source: [CacheParameterGroupApi](amazon_elasticache/apis/cache_parameter_group_api.py)

<details>
<summary><code>def create_cache_parameter_group(body: ActionCreateCacheParameterGroupRequest | ActionCreateCacheParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCacheParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Amazon ElastiCache cache parameter group. An ElastiCache cache parameter group is a collection of parameters and their values that are applied to all of the nodes in any cluster or replication group using the CacheParameterGroup. A newly created CacheParameterGroup is an exact duplicate of the default parameter group for the CacheParameterGroupFamily. To customize the newly created CacheParameterGroup you can change the values of specific parameters. For more information, see: ModifyCacheParameterGroup in the ElastiCache API Reference. Parameters and Parameter Groups in the ElastiCache User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache_parameter_group_api.with_raw_response.create_cache_parameter_group(
    ActionCreateCacheParameterGroupRequest(
        cache_parameter_group_name="some example string",
        cache_parameter_group_family="some example string",
        description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCacheParameterGroupErrorBody
```

**Async**

```python
result = await async_client.cache_parameter_group_api.with_raw_response.create_cache_parameter_group(
    ActionCreateCacheParameterGroupRequest(
        cache_parameter_group_name="some example string",
        cache_parameter_group_family="some example string",
        description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCacheParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateCacheParameterGroupRequest](amazon_elasticache/models/action_create_cache_parameter_group_request.py) \| [ActionCreateCacheParameterGroupRequestDict](amazon_elasticache/models/action_create_cache_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CreateCacheParameterGroupErrorBody](amazon_elasticache/errors/create_cache_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCacheParameterGroupErrorBody](amazon_elasticache/errors/create_cache_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_cache_parameter_group(body: ActionDeleteCacheParameterGroupRequest | ActionDeleteCacheParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCacheParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified cache parameter group. You cannot delete a cache parameter group if it is associated with any cache clusters. You cannot delete the default cache parameter groups in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache_parameter_group_api.with_raw_response.delete_cache_parameter_group(
    ActionDeleteCacheParameterGroupRequest(cache_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCacheParameterGroupErrorBody
```

**Async**

```python
result = await async_client.cache_parameter_group_api.with_raw_response.delete_cache_parameter_group(
    ActionDeleteCacheParameterGroupRequest(cache_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCacheParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteCacheParameterGroupRequest](amazon_elasticache/models/action_delete_cache_parameter_group_request.py) \| [ActionDeleteCacheParameterGroupRequestDict](amazon_elasticache/models/action_delete_cache_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DeleteCacheParameterGroupErrorBody](amazon_elasticache/errors/delete_cache_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCacheParameterGroupErrorBody](amazon_elasticache/errors/delete_cache_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_cache_parameter_groups(body: ActionDescribeCacheParameterGroupsRequest | ActionDescribeCacheParameterGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCacheParameterGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of cache parameter group descriptions. If a cache parameter group name is specified, the list contains only the descriptions for that group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache_parameter_group_api.with_raw_response.describe_cache_parameter_groups(
    ActionDescribeCacheParameterGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCacheParameterGroupsErrorBody
```

**Async**

```python
result = await async_client.cache_parameter_group_api.with_raw_response.describe_cache_parameter_groups(
    ActionDescribeCacheParameterGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCacheParameterGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeCacheParameterGroupsRequest](amazon_elasticache/models/action_describe_cache_parameter_groups_request.py) \| [ActionDescribeCacheParameterGroupsRequestDict](amazon_elasticache/models/action_describe_cache_parameter_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeCacheParameterGroupsErrorBody](amazon_elasticache/errors/describe_cache_parameter_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCacheParameterGroupsErrorBody](amazon_elasticache/errors/describe_cache_parameter_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_cache_parameter_group(body: ActionModifyCacheParameterGroupRequest | ActionModifyCacheParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyCacheParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the parameters of a cache parameter group. You can modify up to 20 parameters in a single request by submitting a list parameter name and value pairs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache_parameter_group_api.with_raw_response.modify_cache_parameter_group(
    ActionModifyCacheParameterGroupRequest(
        cache_parameter_group_name="some example string", parameter_name_values=[ParameterNameValue()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyCacheParameterGroupErrorBody
```

**Async**

```python
result = await async_client.cache_parameter_group_api.with_raw_response.modify_cache_parameter_group(
    ActionModifyCacheParameterGroupRequest(
        cache_parameter_group_name="some example string", parameter_name_values=[ParameterNameValue()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyCacheParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyCacheParameterGroupRequest](amazon_elasticache/models/action_modify_cache_parameter_group_request.py) \| [ActionModifyCacheParameterGroupRequestDict](amazon_elasticache/models/action_modify_cache_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [ModifyCacheParameterGroupErrorBody](amazon_elasticache/errors/modify_cache_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyCacheParameterGroupErrorBody](amazon_elasticache/errors/modify_cache_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_cache_parameter_group(body: ActionResetCacheParameterGroupRequest | ActionResetCacheParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResetCacheParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the parameters of a cache parameter group to the engine or system default value. You can reset specific parameters by submitting a list of parameter names. To reset the entire cache parameter group, specify the ResetAllParameters and CacheParameterGroupName parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache_parameter_group_api.with_raw_response.reset_cache_parameter_group(
    ActionResetCacheParameterGroupRequest(cache_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetCacheParameterGroupErrorBody
```

**Async**

```python
result = await async_client.cache_parameter_group_api.with_raw_response.reset_cache_parameter_group(
    ActionResetCacheParameterGroupRequest(cache_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetCacheParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionResetCacheParameterGroupRequest](amazon_elasticache/models/action_reset_cache_parameter_group_request.py) \| [ActionResetCacheParameterGroupRequestDict](amazon_elasticache/models/action_reset_cache_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [ResetCacheParameterGroupErrorBody](amazon_elasticache/errors/reset_cache_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResetCacheParameterGroupErrorBody](amazon_elasticache/errors/reset_cache_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CacheSecurityGroupApi

> Source: [CacheSecurityGroupApi](amazon_elasticache/apis/cache_security_group_api.py)

<details>
<summary><code>def create_cache_security_group(body: ActionCreateCacheSecurityGroupRequest | ActionCreateCacheSecurityGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCacheSecurityGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new cache security group. Use a cache security group to control access to one or more clusters. Cache security groups are only used when you are creating a cluster outside of an Amazon Virtual Private Cloud (Amazon VPC). If you are creating a cluster inside of a VPC, use a cache subnet group instead. For more information, see CreateCacheSubnetGroup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache_security_group_api.with_raw_response.create_cache_security_group(
    ActionCreateCacheSecurityGroupRequest(
        cache_security_group_name="some example string", description="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCacheSecurityGroupErrorBody
```

**Async**

```python
result = await async_client.cache_security_group_api.with_raw_response.create_cache_security_group(
    ActionCreateCacheSecurityGroupRequest(
        cache_security_group_name="some example string", description="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCacheSecurityGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateCacheSecurityGroupRequest](amazon_elasticache/models/action_create_cache_security_group_request.py) \| [ActionCreateCacheSecurityGroupRequestDict](amazon_elasticache/models/action_create_cache_security_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CreateCacheSecurityGroupErrorBody](amazon_elasticache/errors/create_cache_security_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCacheSecurityGroupErrorBody](amazon_elasticache/errors/create_cache_security_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_cache_security_group(body: ActionDeleteCacheSecurityGroupRequest | ActionDeleteCacheSecurityGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCacheSecurityGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a cache security group. You cannot delete a cache security group if it is associated with any clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache_security_group_api.with_raw_response.delete_cache_security_group(
    ActionDeleteCacheSecurityGroupRequest(cache_security_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCacheSecurityGroupErrorBody
```

**Async**

```python
result = await async_client.cache_security_group_api.with_raw_response.delete_cache_security_group(
    ActionDeleteCacheSecurityGroupRequest(cache_security_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCacheSecurityGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteCacheSecurityGroupRequest](amazon_elasticache/models/action_delete_cache_security_group_request.py) \| [ActionDeleteCacheSecurityGroupRequestDict](amazon_elasticache/models/action_delete_cache_security_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DeleteCacheSecurityGroupErrorBody](amazon_elasticache/errors/delete_cache_security_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCacheSecurityGroupErrorBody](amazon_elasticache/errors/delete_cache_security_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_cache_security_groups(body: ActionDescribeCacheSecurityGroupsRequest | ActionDescribeCacheSecurityGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCacheSecurityGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of cache security group descriptions. If a cache security group name is specified, the list contains only the description of that group. This applicable only when you have ElastiCache in Classic setup

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache_security_group_api.with_raw_response.describe_cache_security_groups(
    ActionDescribeCacheSecurityGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCacheSecurityGroupsErrorBody
```

**Async**

```python
result = await async_client.cache_security_group_api.with_raw_response.describe_cache_security_groups(
    ActionDescribeCacheSecurityGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCacheSecurityGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeCacheSecurityGroupsRequest](amazon_elasticache/models/action_describe_cache_security_groups_request.py) \| [ActionDescribeCacheSecurityGroupsRequestDict](amazon_elasticache/models/action_describe_cache_security_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeCacheSecurityGroupsErrorBody](amazon_elasticache/errors/describe_cache_security_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCacheSecurityGroupsErrorBody](amazon_elasticache/errors/describe_cache_security_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CacheSubnetGroupApi

> Source: [CacheSubnetGroupApi](amazon_elasticache/apis/cache_subnet_group_api.py)

<details>
<summary><code>def create_cache_subnet_group(body: ActionCreateCacheSubnetGroupRequest | ActionCreateCacheSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCacheSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new cache subnet group. Use this parameter only when you are creating a cluster in an Amazon Virtual Private Cloud (Amazon VPC).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache_subnet_group_api.with_raw_response.create_cache_subnet_group(
    ActionCreateCacheSubnetGroupRequest(
        cache_subnet_group_name="some example string",
        cache_subnet_group_description="some example string",
        subnet_ids=["some example string"],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCacheSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.cache_subnet_group_api.with_raw_response.create_cache_subnet_group(
    ActionCreateCacheSubnetGroupRequest(
        cache_subnet_group_name="some example string",
        cache_subnet_group_description="some example string",
        subnet_ids=["some example string"],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCacheSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateCacheSubnetGroupRequest](amazon_elasticache/models/action_create_cache_subnet_group_request.py) \| [ActionCreateCacheSubnetGroupRequestDict](amazon_elasticache/models/action_create_cache_subnet_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CreateCacheSubnetGroupErrorBody](amazon_elasticache/errors/create_cache_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCacheSubnetGroupErrorBody](amazon_elasticache/errors/create_cache_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_cache_subnet_group(body: ActionDeleteCacheSubnetGroupRequest | ActionDeleteCacheSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCacheSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a cache subnet group. You cannot delete a default cache subnet group or one that is associated with any clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache_subnet_group_api.with_raw_response.delete_cache_subnet_group(
    ActionDeleteCacheSubnetGroupRequest(cache_subnet_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCacheSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.cache_subnet_group_api.with_raw_response.delete_cache_subnet_group(
    ActionDeleteCacheSubnetGroupRequest(cache_subnet_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCacheSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteCacheSubnetGroupRequest](amazon_elasticache/models/action_delete_cache_subnet_group_request.py) \| [ActionDeleteCacheSubnetGroupRequestDict](amazon_elasticache/models/action_delete_cache_subnet_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DeleteCacheSubnetGroupErrorBody](amazon_elasticache/errors/delete_cache_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCacheSubnetGroupErrorBody](amazon_elasticache/errors/delete_cache_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_cache_subnet_groups(body: ActionDescribeCacheSubnetGroupsRequest | ActionDescribeCacheSubnetGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCacheSubnetGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of cache subnet group descriptions. If a subnet group name is specified, the list contains only the description of that group. This is applicable only when you have ElastiCache in VPC setup. All ElastiCache clusters now launch in VPC by default.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache_subnet_group_api.with_raw_response.describe_cache_subnet_groups(
    ActionDescribeCacheSubnetGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCacheSubnetGroupsErrorBody
```

**Async**

```python
result = await async_client.cache_subnet_group_api.with_raw_response.describe_cache_subnet_groups(
    ActionDescribeCacheSubnetGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCacheSubnetGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeCacheSubnetGroupsRequest](amazon_elasticache/models/action_describe_cache_subnet_groups_request.py) \| [ActionDescribeCacheSubnetGroupsRequestDict](amazon_elasticache/models/action_describe_cache_subnet_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeCacheSubnetGroupsErrorBody](amazon_elasticache/errors/describe_cache_subnet_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCacheSubnetGroupsErrorBody](amazon_elasticache/errors/describe_cache_subnet_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_cache_subnet_group(body: ActionModifyCacheSubnetGroupRequest | ActionModifyCacheSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyCacheSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an existing cache subnet group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache_subnet_group_api.with_raw_response.modify_cache_subnet_group(
    ActionModifyCacheSubnetGroupRequest(cache_subnet_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyCacheSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.cache_subnet_group_api.with_raw_response.modify_cache_subnet_group(
    ActionModifyCacheSubnetGroupRequest(cache_subnet_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyCacheSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyCacheSubnetGroupRequest](amazon_elasticache/models/action_modify_cache_subnet_group_request.py) \| [ActionModifyCacheSubnetGroupRequestDict](amazon_elasticache/models/action_modify_cache_subnet_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [ModifyCacheSubnetGroupErrorBody](amazon_elasticache/errors/modify_cache_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyCacheSubnetGroupErrorBody](amazon_elasticache/errors/modify_cache_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## GlobalReplicationGroupApi

> Source: [GlobalReplicationGroupApi](amazon_elasticache/apis/global_replication_group_api.py)

<details>
<summary><code>def create_global_replication_group(body: ActionCreateGlobalReplicationGroupRequest | ActionCreateGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGlobalReplicationGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Global Datastore offers fully managed, fast, reliable and secure cross-region replication. Using Global Datastore with Valkey or Redis OSS, you can create cross-region read replica clusters for ElastiCache to enable low-latency reads and disaster recovery across regions. For more information, see Replication Across Regions Using Global Datastore. The GlobalReplicationGroupIdSuffix is the name of the Global datastore. The PrimaryReplicationGroupId represents the name of the primary cluster that accepts writes and will replicate updates to the secondary cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_replication_group_api.with_raw_response.create_global_replication_group(
    ActionCreateGlobalReplicationGroupRequest(
        global_replication_group_id_suffix="some example string", primary_replication_group_id="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGlobalReplicationGroupErrorBody
```

**Async**

```python
result = await async_client.global_replication_group_api.with_raw_response.create_global_replication_group(
    ActionCreateGlobalReplicationGroupRequest(
        global_replication_group_id_suffix="some example string", primary_replication_group_id="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGlobalReplicationGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateGlobalReplicationGroupRequest](amazon_elasticache/models/action_create_global_replication_group_request.py) \| [ActionCreateGlobalReplicationGroupRequestDict](amazon_elasticache/models/action_create_global_replication_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CreateGlobalReplicationGroupErrorBody](amazon_elasticache/errors/create_global_replication_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGlobalReplicationGroupErrorBody](amazon_elasticache/errors/create_global_replication_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_global_replication_group(body: ActionDeleteGlobalReplicationGroupRequest | ActionDeleteGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteGlobalReplicationGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deleting a Global datastore is a two-step process: First, you must DisassociateGlobalReplicationGroup to remove the secondary clusters in the Global datastore. Once the Global datastore contains only the primary cluster, you can use the DeleteGlobalReplicationGroup API to delete the Global datastore while retainining the primary cluster using RetainPrimaryReplicationGroup=true. Since the Global Datastore has only a primary cluster, you can delete the Global Datastore while retaining the primary by setting RetainPrimaryReplicationGroup=true. The primary cluster is never deleted when deleting a Global Datastore. It can only be deleted when it no longer is associated with any Global Datastore. When you receive a successful response from this operation, Amazon ElastiCache immediately begins deleting the selected resources; you cannot cancel or revert this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_replication_group_api.with_raw_response.delete_global_replication_group(
    ActionDeleteGlobalReplicationGroupRequest(
        global_replication_group_id="some example string", retain_primary_replication_group=True
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGlobalReplicationGroupErrorBody
```

**Async**

```python
result = await async_client.global_replication_group_api.with_raw_response.delete_global_replication_group(
    ActionDeleteGlobalReplicationGroupRequest(
        global_replication_group_id="some example string", retain_primary_replication_group=True
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGlobalReplicationGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteGlobalReplicationGroupRequest](amazon_elasticache/models/action_delete_global_replication_group_request.py) \| [ActionDeleteGlobalReplicationGroupRequestDict](amazon_elasticache/models/action_delete_global_replication_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DeleteGlobalReplicationGroupErrorBody](amazon_elasticache/errors/delete_global_replication_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteGlobalReplicationGroupErrorBody](amazon_elasticache/errors/delete_global_replication_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_global_replication_groups(body: ActionDescribeGlobalReplicationGroupsRequest | ActionDescribeGlobalReplicationGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGlobalReplicationGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a particular global replication group. If no identifier is specified, returns information about all Global datastores.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_replication_group_api.with_raw_response.describe_global_replication_groups(
    ActionDescribeGlobalReplicationGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGlobalReplicationGroupsErrorBody
```

**Async**

```python
result = await async_client.global_replication_group_api.with_raw_response.describe_global_replication_groups(
    ActionDescribeGlobalReplicationGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGlobalReplicationGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeGlobalReplicationGroupsRequest](amazon_elasticache/models/action_describe_global_replication_groups_request.py) \| [ActionDescribeGlobalReplicationGroupsRequestDict](amazon_elasticache/models/action_describe_global_replication_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeGlobalReplicationGroupsErrorBody](amazon_elasticache/errors/describe_global_replication_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGlobalReplicationGroupsErrorBody](amazon_elasticache/errors/describe_global_replication_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_global_replication_group(body: ActionDisassociateGlobalReplicationGroupRequest | ActionDisassociateGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateGlobalReplicationGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove a secondary cluster from the Global datastore using the Global datastore name. The secondary cluster will no longer receive updates from the primary cluster, but will remain as a standalone cluster in that Amazon region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_replication_group_api.with_raw_response.disassociate_global_replication_group(
    ActionDisassociateGlobalReplicationGroupRequest(
        global_replication_group_id="some example string",
        replication_group_id="some example string",
        replication_group_region="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateGlobalReplicationGroupErrorBody
```

**Async**

```python
result = await async_client.global_replication_group_api.with_raw_response.disassociate_global_replication_group(
    ActionDisassociateGlobalReplicationGroupRequest(
        global_replication_group_id="some example string",
        replication_group_id="some example string",
        replication_group_region="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateGlobalReplicationGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDisassociateGlobalReplicationGroupRequest](amazon_elasticache/models/action_disassociate_global_replication_group_request.py) \| [ActionDisassociateGlobalReplicationGroupRequestDict](amazon_elasticache/models/action_disassociate_global_replication_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DisassociateGlobalReplicationGroupErrorBody](amazon_elasticache/errors/disassociate_global_replication_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateGlobalReplicationGroupErrorBody](amazon_elasticache/errors/disassociate_global_replication_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_global_replication_group(body: ActionModifyGlobalReplicationGroupRequest | ActionModifyGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyGlobalReplicationGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the settings for a Global datastore.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_replication_group_api.with_raw_response.modify_global_replication_group(
    ActionModifyGlobalReplicationGroupRequest(global_replication_group_id="some example string", apply_immediately=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyGlobalReplicationGroupErrorBody
```

**Async**

```python
result = await async_client.global_replication_group_api.with_raw_response.modify_global_replication_group(
    ActionModifyGlobalReplicationGroupRequest(global_replication_group_id="some example string", apply_immediately=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyGlobalReplicationGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyGlobalReplicationGroupRequest](amazon_elasticache/models/action_modify_global_replication_group_request.py) \| [ActionModifyGlobalReplicationGroupRequestDict](amazon_elasticache/models/action_modify_global_replication_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [ModifyGlobalReplicationGroupErrorBody](amazon_elasticache/errors/modify_global_replication_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyGlobalReplicationGroupErrorBody](amazon_elasticache/errors/modify_global_replication_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Migration

> Source: [Migration](amazon_elasticache/apis/migration.py)

<details>
<summary><code>def start_migration(body: ActionStartMigrationRequest | ActionStartMigrationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartMigrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the migration of data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.migration.with_raw_response.start_migration(ActionStartMigrationRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMigrationErrorBody
```

**Async**

```python
result = await async_client.migration.with_raw_response.start_migration(ActionStartMigrationRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMigrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionStartMigrationRequest](amazon_elasticache/models/action_start_migration_request.py) \| [ActionStartMigrationRequestDict](amazon_elasticache/models/action_start_migration_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [StartMigrationErrorBody](amazon_elasticache/errors/start_migration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartMigrationErrorBody](amazon_elasticache/errors/start_migration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_migration(body: ActionStopMigrationRequest | ActionStopMigrationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopMigrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops an ongoing data sync between the source and the serverless cache. The migration remains open and the data sync can be restarted. This operation is valid only while the migration is syncing; during cutover it returns InvalidServerlessCacheStateFault.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.migration.with_raw_response.stop_migration(
    ActionStopMigrationRequest(serverless_cache_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopMigrationErrorBody
```

**Async**

```python
result = await async_client.migration.with_raw_response.stop_migration(
    ActionStopMigrationRequest(serverless_cache_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopMigrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionStopMigrationRequest](amazon_elasticache/models/action_stop_migration_request.py) \| [ActionStopMigrationRequestDict](amazon_elasticache/models/action_stop_migration_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [StopMigrationErrorBody](amazon_elasticache/errors/stop_migration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopMigrationErrorBody](amazon_elasticache/errors/stop_migration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_migration(body: ActionTestMigrationRequest | ActionTestMigrationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TestMigrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Async API to test connection between source and target replication group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.migration.with_raw_response.test_migration(
    ActionTestMigrationRequest(
        replication_group_id="some example string", customer_node_endpoint_list=[CustomerNodeEndpoint()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestMigrationErrorBody
```

**Async**

```python
result = await async_client.migration.with_raw_response.test_migration(
    ActionTestMigrationRequest(
        replication_group_id="some example string", customer_node_endpoint_list=[CustomerNodeEndpoint()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestMigrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionTestMigrationRequest](amazon_elasticache/models/action_test_migration_request.py) \| [ActionTestMigrationRequestDict](amazon_elasticache/models/action_test_migration_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [TestMigrationErrorBody](amazon_elasticache/errors/test_migration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TestMigrationErrorBody](amazon_elasticache/errors/test_migration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_elasticache/apis/operations.py)

<details>
<summary><code>def authorize_cache_security_group_ingress(body: ActionAuthorizeCacheSecurityGroupIngressRequest | ActionAuthorizeCacheSecurityGroupIngressRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AuthorizeCacheSecurityGroupIngressErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows network ingress to a cache security group. Applications using ElastiCache must be running on Amazon EC2, and Amazon EC2 security groups are used as the authorization mechanism. You cannot authorize ingress from an Amazon EC2 security group in one region to an ElastiCache cluster in another region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.authorize_cache_security_group_ingress(
    ActionAuthorizeCacheSecurityGroupIngressRequest(
        cache_security_group_name="some example string",
        ec2_security_group_name="some example string",
        ec2_security_group_owner_id="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AuthorizeCacheSecurityGroupIngressErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.authorize_cache_security_group_ingress(
    ActionAuthorizeCacheSecurityGroupIngressRequest(
        cache_security_group_name="some example string",
        ec2_security_group_name="some example string",
        ec2_security_group_owner_id="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AuthorizeCacheSecurityGroupIngressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAuthorizeCacheSecurityGroupIngressRequest](amazon_elasticache/models/action_authorize_cache_security_group_ingress_request.py) \| [ActionAuthorizeCacheSecurityGroupIngressRequestDict](amazon_elasticache/models/action_authorize_cache_security_group_ingress_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [AuthorizeCacheSecurityGroupIngressErrorBody](amazon_elasticache/errors/authorize_cache_security_group_ingress_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AuthorizeCacheSecurityGroupIngressErrorBody](amazon_elasticache/errors/authorize_cache_security_group_ingress_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def complete_migration(body: ActionCompleteMigrationRequest | ActionCompleteMigrationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CompleteMigrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Completes the migration of data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.complete_migration(ActionCompleteMigrationRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompleteMigrationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.complete_migration(ActionCompleteMigrationRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompleteMigrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCompleteMigrationRequest](amazon_elasticache/models/action_complete_migration_request.py) \| [ActionCompleteMigrationRequestDict](amazon_elasticache/models/action_complete_migration_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CompleteMigrationErrorBody](amazon_elasticache/errors/complete_migration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CompleteMigrationErrorBody](amazon_elasticache/errors/complete_migration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def copy_serverless_cache_snapshot(body: ActionCopyServerlessCacheSnapshotRequest | ActionCopyServerlessCacheSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CopyServerlessCacheSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a copy of an existing serverless cache’s snapshot. Available for Valkey, Redis OSS and Serverless Memcached only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.copy_serverless_cache_snapshot(
    ActionCopyServerlessCacheSnapshotRequest(
        source_serverless_cache_snapshot_name="some example string",
        target_serverless_cache_snapshot_name="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyServerlessCacheSnapshotErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.copy_serverless_cache_snapshot(
    ActionCopyServerlessCacheSnapshotRequest(
        source_serverless_cache_snapshot_name="some example string",
        target_serverless_cache_snapshot_name="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyServerlessCacheSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCopyServerlessCacheSnapshotRequest](amazon_elasticache/models/action_copy_serverless_cache_snapshot_request.py) \| [ActionCopyServerlessCacheSnapshotRequestDict](amazon_elasticache/models/action_copy_serverless_cache_snapshot_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CopyServerlessCacheSnapshotErrorBody](amazon_elasticache/errors/copy_serverless_cache_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CopyServerlessCacheSnapshotErrorBody](amazon_elasticache/errors/copy_serverless_cache_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def copy_snapshot(body: ActionCopySnapshotRequest | ActionCopySnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CopySnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Makes a copy of an existing snapshot. This operation is valid for Valkey or Redis OSS only. Users or groups that have permissions to use the CopySnapshot operation can create their own Amazon S3 buckets and copy snapshots to it. To control access to your snapshots, use an IAM policy to control who has the ability to use the CopySnapshot operation. For more information about using IAM to control the use of ElastiCache operations, see Exporting Snapshots and Authentication & Access Control. You could receive the following error messages. Error Messages Error Message: The S3 bucket %s is outside of the region. Solution: Create an Amazon S3 bucket in the same region as your snapshot. For more information, see Step 1: Create an Amazon S3 Bucket in the ElastiCache User Guide. Error Message: The S3 bucket %s does not exist. Solution: Create an Amazon S3 bucket in the same region as your snapshot. For more information, see Step 1: Create an Amazon S3 Bucket in the ElastiCache User Guide. Error Message: The S3 bucket %s is not owned by the authenticated user. Solution: Create an Amazon S3 bucket in the same region as your snapshot. For more information, see Step 1: Create an Amazon S3 Bucke

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.copy_snapshot(
    ActionCopySnapshotRequest(source_snapshot_name="some example string", target_snapshot_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopySnapshotErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.copy_snapshot(
    ActionCopySnapshotRequest(source_snapshot_name="some example string", target_snapshot_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopySnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCopySnapshotRequest](amazon_elasticache/models/action_copy_snapshot_request.py) \| [ActionCopySnapshotRequestDict](amazon_elasticache/models/action_copy_snapshot_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CopySnapshotErrorBody](amazon_elasticache/errors/copy_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CopySnapshotErrorBody](amazon_elasticache/errors/copy_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def decrease_node_groups_in_global_replication_group(body: ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest | ActionDecreaseNodeGroupsInGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DecreaseNodeGroupsInGlobalReplicationGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Decreases the number of node groups in a Global datastore

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.decrease_node_groups_in_global_replication_group(
    ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest(
        global_replication_group_id="some example string", node_group_count=1, apply_immediately=True
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecreaseNodeGroupsInGlobalReplicationGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.decrease_node_groups_in_global_replication_group(
    ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest(
        global_replication_group_id="some example string", node_group_count=1, apply_immediately=True
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecreaseNodeGroupsInGlobalReplicationGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest](amazon_elasticache/models/action_decrease_node_groups_in_global_replication_group_request.py) \| [ActionDecreaseNodeGroupsInGlobalReplicationGroupRequestDict](amazon_elasticache/models/action_decrease_node_groups_in_global_replication_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DecreaseNodeGroupsInGlobalReplicationGroupErrorBody](amazon_elasticache/errors/decrease_node_groups_in_global_replication_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DecreaseNodeGroupsInGlobalReplicationGroupErrorBody](amazon_elasticache/errors/decrease_node_groups_in_global_replication_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def decrease_replica_count(body: ActionDecreaseReplicaCountRequest | ActionDecreaseReplicaCountRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DecreaseReplicaCountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Dynamically decreases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication group or the number of replica nodes in one or more node groups (shards) of a Valkey or Redis OSS (cluster mode enabled) replication group. This operation is performed with no cluster down time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.decrease_replica_count(
    ActionDecreaseReplicaCountRequest(replication_group_id="some example string", apply_immediately=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecreaseReplicaCountErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.decrease_replica_count(
    ActionDecreaseReplicaCountRequest(replication_group_id="some example string", apply_immediately=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecreaseReplicaCountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDecreaseReplicaCountRequest](amazon_elasticache/models/action_decrease_replica_count_request.py) \| [ActionDecreaseReplicaCountRequestDict](amazon_elasticache/models/action_decrease_replica_count_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DecreaseReplicaCountErrorBody](amazon_elasticache/errors/decrease_replica_count_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DecreaseReplicaCountErrorBody](amazon_elasticache/errors/decrease_replica_count_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_replication_group(body: ActionDeleteReplicationGroupRequest | ActionDeleteReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteReplicationGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing replication group. By default, this operation deletes the entire replication group, including the primary/primaries and all of the read replicas. If the replication group has only one primary, you can optionally delete only the read replicas, while retaining the primary by setting RetainPrimaryCluster=true. When you receive a successful response from this operation, Amazon ElastiCache immediately begins deleting the selected resources; you cannot cancel or revert this operation. CreateSnapshot permission is required to create a final snapshot. Without this permission, the API call will fail with an Access Denied exception. This operation is valid for Redis OSS only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_replication_group(
    ActionDeleteReplicationGroupRequest(replication_group_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_replication_group(
    ActionDeleteReplicationGroupRequest(replication_group_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteReplicationGroupRequest](amazon_elasticache/models/action_delete_replication_group_request.py) \| [ActionDeleteReplicationGroupRequestDict](amazon_elasticache/models/action_delete_replication_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DeleteReplicationGroupErrorBody](amazon_elasticache/errors/delete_replication_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteReplicationGroupErrorBody](amazon_elasticache/errors/delete_replication_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_cache_engine_versions(body: ActionDescribeCacheEngineVersionsRequest | ActionDescribeCacheEngineVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the available cache engines and their versions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_cache_engine_versions(ActionDescribeCacheEngineVersionsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_cache_engine_versions(
    ActionDescribeCacheEngineVersionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeCacheEngineVersionsRequest](amazon_elasticache/models/action_describe_cache_engine_versions_request.py) \| [ActionDescribeCacheEngineVersionsRequestDict](amazon_elasticache/models/action_describe_cache_engine_versions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [RawError](amazon_elasticache/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_elasticache/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_cache_parameters(body: ActionDescribeCacheParametersRequest | ActionDescribeCacheParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCacheParametersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the detailed parameter list for a particular cache parameter group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_cache_parameters(
    ActionDescribeCacheParametersRequest(cache_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCacheParametersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_cache_parameters(
    ActionDescribeCacheParametersRequest(cache_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCacheParametersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeCacheParametersRequest](amazon_elasticache/models/action_describe_cache_parameters_request.py) \| [ActionDescribeCacheParametersRequestDict](amazon_elasticache/models/action_describe_cache_parameters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeCacheParametersErrorBody](amazon_elasticache/errors/describe_cache_parameters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCacheParametersErrorBody](amazon_elasticache/errors/describe_cache_parameters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_engine_default_parameters(body: ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEngineDefaultParametersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the default engine and system parameter information for the specified cache engine.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_engine_default_parameters(
    ActionDescribeEngineDefaultParametersRequest(cache_parameter_group_family="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEngineDefaultParametersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_engine_default_parameters(
    ActionDescribeEngineDefaultParametersRequest(cache_parameter_group_family="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEngineDefaultParametersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeEngineDefaultParametersRequest](amazon_elasticache/models/action_describe_engine_default_parameters_request.py) \| [ActionDescribeEngineDefaultParametersRequestDict](amazon_elasticache/models/action_describe_engine_default_parameters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeEngineDefaultParametersErrorBody](amazon_elasticache/errors/describe_engine_default_parameters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEngineDefaultParametersErrorBody](amazon_elasticache/errors/describe_engine_default_parameters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_events(body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns events related to clusters, cache security groups, and cache parameter groups. You can obtain events specific to a particular cluster, cache security group, or cache parameter group by providing the name as a parameter. By default, only the events occurring within the last hour are returned; however, you can retrieve up to 14 days' worth of events if necessary.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_events(ActionDescribeEventsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_events(ActionDescribeEventsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeEventsRequest](amazon_elasticache/models/action_describe_events_request.py) \| [ActionDescribeEventsRequestDict](amazon_elasticache/models/action_describe_events_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeEventsErrorBody](amazon_elasticache/errors/describe_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventsErrorBody](amazon_elasticache/errors/describe_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_reserved_cache_nodes(body: ActionDescribeReservedCacheNodesRequest | ActionDescribeReservedCacheNodesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReservedCacheNodesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about reserved cache nodes for this account, or about a specified reserved cache node.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_reserved_cache_nodes(ActionDescribeReservedCacheNodesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReservedCacheNodesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_reserved_cache_nodes(
    ActionDescribeReservedCacheNodesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReservedCacheNodesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeReservedCacheNodesRequest](amazon_elasticache/models/action_describe_reserved_cache_nodes_request.py) \| [ActionDescribeReservedCacheNodesRequestDict](amazon_elasticache/models/action_describe_reserved_cache_nodes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeReservedCacheNodesErrorBody](amazon_elasticache/errors/describe_reserved_cache_nodes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReservedCacheNodesErrorBody](amazon_elasticache/errors/describe_reserved_cache_nodes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_reserved_cache_nodes_offerings(body: ActionDescribeReservedCacheNodesOfferingsRequest | ActionDescribeReservedCacheNodesOfferingsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReservedCacheNodesOfferingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists available reserved cache node offerings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_reserved_cache_nodes_offerings(
    ActionDescribeReservedCacheNodesOfferingsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReservedCacheNodesOfferingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_reserved_cache_nodes_offerings(
    ActionDescribeReservedCacheNodesOfferingsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReservedCacheNodesOfferingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeReservedCacheNodesOfferingsRequest](amazon_elasticache/models/action_describe_reserved_cache_nodes_offerings_request.py) \| [ActionDescribeReservedCacheNodesOfferingsRequestDict](amazon_elasticache/models/action_describe_reserved_cache_nodes_offerings_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeReservedCacheNodesOfferingsErrorBody](amazon_elasticache/errors/describe_reserved_cache_nodes_offerings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReservedCacheNodesOfferingsErrorBody](amazon_elasticache/errors/describe_reserved_cache_nodes_offerings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_service_updates(body: ActionDescribeServiceUpdatesRequest | ActionDescribeServiceUpdatesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeServiceUpdatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details of the service updates

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_service_updates(ActionDescribeServiceUpdatesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServiceUpdatesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_service_updates(ActionDescribeServiceUpdatesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServiceUpdatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeServiceUpdatesRequest](amazon_elasticache/models/action_describe_service_updates_request.py) \| [ActionDescribeServiceUpdatesRequestDict](amazon_elasticache/models/action_describe_service_updates_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeServiceUpdatesErrorBody](amazon_elasticache/errors/describe_service_updates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeServiceUpdatesErrorBody](amazon_elasticache/errors/describe_service_updates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def failover_global_replication_group(body: ActionFailoverGlobalReplicationGroupRequest | ActionFailoverGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, FailoverGlobalReplicationGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Used to failover the primary region to a secondary region. The secondary region will become primary, and all other clusters will become secondary.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.failover_global_replication_group(
    ActionFailoverGlobalReplicationGroupRequest(
        global_replication_group_id="some example string",
        primary_region="some example string",
        primary_replication_group_id="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FailoverGlobalReplicationGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.failover_global_replication_group(
    ActionFailoverGlobalReplicationGroupRequest(
        global_replication_group_id="some example string",
        primary_region="some example string",
        primary_replication_group_id="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FailoverGlobalReplicationGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionFailoverGlobalReplicationGroupRequest](amazon_elasticache/models/action_failover_global_replication_group_request.py) \| [ActionFailoverGlobalReplicationGroupRequestDict](amazon_elasticache/models/action_failover_global_replication_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [FailoverGlobalReplicationGroupErrorBody](amazon_elasticache/errors/failover_global_replication_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[FailoverGlobalReplicationGroupErrorBody](amazon_elasticache/errors/failover_global_replication_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def increase_node_groups_in_global_replication_group(body: ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest | ActionIncreaseNodeGroupsInGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, IncreaseNodeGroupsInGlobalReplicationGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Increase the number of node groups in the Global datastore

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.increase_node_groups_in_global_replication_group(
    ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest(
        global_replication_group_id="some example string", node_group_count=1, apply_immediately=True
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IncreaseNodeGroupsInGlobalReplicationGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.increase_node_groups_in_global_replication_group(
    ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest(
        global_replication_group_id="some example string", node_group_count=1, apply_immediately=True
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IncreaseNodeGroupsInGlobalReplicationGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest](amazon_elasticache/models/action_increase_node_groups_in_global_replication_group_request.py) \| [ActionIncreaseNodeGroupsInGlobalReplicationGroupRequestDict](amazon_elasticache/models/action_increase_node_groups_in_global_replication_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [IncreaseNodeGroupsInGlobalReplicationGroupErrorBody](amazon_elasticache/errors/increase_node_groups_in_global_replication_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[IncreaseNodeGroupsInGlobalReplicationGroupErrorBody](amazon_elasticache/errors/increase_node_groups_in_global_replication_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def increase_replica_count(body: ActionIncreaseReplicaCountRequest | ActionIncreaseReplicaCountRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, IncreaseReplicaCountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Dynamically increases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication group or the number of replica nodes in one or more node groups (shards) of a Valkey or Redis OSS (cluster mode enabled) replication group. This operation is performed with no cluster down time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.increase_replica_count(
    ActionIncreaseReplicaCountRequest(replication_group_id="some example string", apply_immediately=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IncreaseReplicaCountErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.increase_replica_count(
    ActionIncreaseReplicaCountRequest(replication_group_id="some example string", apply_immediately=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IncreaseReplicaCountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionIncreaseReplicaCountRequest](amazon_elasticache/models/action_increase_replica_count_request.py) \| [ActionIncreaseReplicaCountRequestDict](amazon_elasticache/models/action_increase_replica_count_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [IncreaseReplicaCountErrorBody](amazon_elasticache/errors/increase_replica_count_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[IncreaseReplicaCountErrorBody](amazon_elasticache/errors/increase_replica_count_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_allowed_node_type_modifications(body: ActionListAllowedNodeTypeModificationsRequest | ActionListAllowedNodeTypeModificationsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAllowedNodeTypeModificationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all available node types that you can scale with your cluster's replication group's current node type. When you use the ModifyCacheCluster or ModifyReplicationGroup operations to scale your cluster or replication group, the value of the CacheNodeType parameter must be one of the node types returned by this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_allowed_node_type_modifications(
    ActionListAllowedNodeTypeModificationsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAllowedNodeTypeModificationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_allowed_node_type_modifications(
    ActionListAllowedNodeTypeModificationsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAllowedNodeTypeModificationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListAllowedNodeTypeModificationsRequest](amazon_elasticache/models/action_list_allowed_node_type_modifications_request.py) \| [ActionListAllowedNodeTypeModificationsRequestDict](amazon_elasticache/models/action_list_allowed_node_type_modifications_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [ListAllowedNodeTypeModificationsErrorBody](amazon_elasticache/errors/list_allowed_node_type_modifications_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAllowedNodeTypeModificationsErrorBody](amazon_elasticache/errors/list_allowed_node_type_modifications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_cache_cluster(body: ActionModifyCacheClusterRequest | ActionModifyCacheClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyCacheClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the settings for a cluster. You can use this operation to change one or more cluster configuration parameters by specifying the parameters and the new values.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_cache_cluster(
    ActionModifyCacheClusterRequest(cache_cluster_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyCacheClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_cache_cluster(
    ActionModifyCacheClusterRequest(cache_cluster_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyCacheClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyCacheClusterRequest](amazon_elasticache/models/action_modify_cache_cluster_request.py) \| [ActionModifyCacheClusterRequestDict](amazon_elasticache/models/action_modify_cache_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [ModifyCacheClusterErrorBody](amazon_elasticache/errors/modify_cache_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyCacheClusterErrorBody](amazon_elasticache/errors/modify_cache_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_replication_group(body: ActionModifyReplicationGroupRequest | ActionModifyReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyReplicationGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the settings for a replication group. This is limited to Valkey and Redis OSS 7 and above. Scaling for Valkey or Redis OSS (cluster mode enabled) in the ElastiCache User Guide ModifyReplicationGroupShardConfiguration in the ElastiCache API Reference This operation is valid for Valkey or Redis OSS only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_replication_group(
    ActionModifyReplicationGroupRequest(replication_group_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_replication_group(
    ActionModifyReplicationGroupRequest(replication_group_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyReplicationGroupRequest](amazon_elasticache/models/action_modify_replication_group_request.py) \| [ActionModifyReplicationGroupRequestDict](amazon_elasticache/models/action_modify_replication_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [ModifyReplicationGroupErrorBody](amazon_elasticache/errors/modify_replication_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyReplicationGroupErrorBody](amazon_elasticache/errors/modify_replication_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_replication_group_shard_configuration(body: ActionModifyReplicationGroupShardConfigurationRequest | ActionModifyReplicationGroupShardConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyReplicationGroupShardConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies a replication group's shards (node groups) by allowing you to add shards, remove shards, or rebalance the keyspaces among existing shards.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_replication_group_shard_configuration(
    ActionModifyReplicationGroupShardConfigurationRequest(
        replication_group_id="some example string", node_group_count=1, apply_immediately=True
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationGroupShardConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_replication_group_shard_configuration(
    ActionModifyReplicationGroupShardConfigurationRequest(
        replication_group_id="some example string", node_group_count=1, apply_immediately=True
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationGroupShardConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyReplicationGroupShardConfigurationRequest](amazon_elasticache/models/action_modify_replication_group_shard_configuration_request.py) \| [ActionModifyReplicationGroupShardConfigurationRequestDict](amazon_elasticache/models/action_modify_replication_group_shard_configuration_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [ModifyReplicationGroupShardConfigurationErrorBody](amazon_elasticache/errors/modify_replication_group_shard_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyReplicationGroupShardConfigurationErrorBody](amazon_elasticache/errors/modify_replication_group_shard_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def prepare_migration(body: ActionPrepareMigrationRequest | ActionPrepareMigrationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PrepareMigrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Prepares the serverless cache for data migration by validating the configuration and setting up the migration resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.prepare_migration(
    ActionPrepareMigrationRequest(
        serverless_cache_name="some example string", customer_node_endpoint_list=[CustomerNodeEndpoint()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PrepareMigrationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.prepare_migration(
    ActionPrepareMigrationRequest(
        serverless_cache_name="some example string", customer_node_endpoint_list=[CustomerNodeEndpoint()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PrepareMigrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPrepareMigrationRequest](amazon_elasticache/models/action_prepare_migration_request.py) \| [ActionPrepareMigrationRequestDict](amazon_elasticache/models/action_prepare_migration_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [PrepareMigrationErrorBody](amazon_elasticache/errors/prepare_migration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PrepareMigrationErrorBody](amazon_elasticache/errors/prepare_migration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def purchase_reserved_cache_nodes_offering(body: ActionPurchaseReservedCacheNodesOfferingRequest | ActionPurchaseReservedCacheNodesOfferingRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PurchaseReservedCacheNodesOfferingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows you to purchase a reserved cache node offering. Reserved nodes are not eligible for cancellation and are non-refundable. For more information, see Managing Costs with Reserved Nodes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.purchase_reserved_cache_nodes_offering(
    ActionPurchaseReservedCacheNodesOfferingRequest(reserved_cache_nodes_offering_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PurchaseReservedCacheNodesOfferingErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.purchase_reserved_cache_nodes_offering(
    ActionPurchaseReservedCacheNodesOfferingRequest(reserved_cache_nodes_offering_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PurchaseReservedCacheNodesOfferingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPurchaseReservedCacheNodesOfferingRequest](amazon_elasticache/models/action_purchase_reserved_cache_nodes_offering_request.py) \| [ActionPurchaseReservedCacheNodesOfferingRequestDict](amazon_elasticache/models/action_purchase_reserved_cache_nodes_offering_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [PurchaseReservedCacheNodesOfferingErrorBody](amazon_elasticache/errors/purchase_reserved_cache_nodes_offering_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PurchaseReservedCacheNodesOfferingErrorBody](amazon_elasticache/errors/purchase_reserved_cache_nodes_offering_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def rebalance_slots_in_global_replication_group(body: ActionRebalanceSlotsInGlobalReplicationGroupRequest | ActionRebalanceSlotsInGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RebalanceSlotsInGlobalReplicationGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Redistribute slots to ensure uniform distribution across existing shards in the cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.rebalance_slots_in_global_replication_group(
    ActionRebalanceSlotsInGlobalReplicationGroupRequest(
        global_replication_group_id="some example string", apply_immediately=True
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebalanceSlotsInGlobalReplicationGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.rebalance_slots_in_global_replication_group(
    ActionRebalanceSlotsInGlobalReplicationGroupRequest(
        global_replication_group_id="some example string", apply_immediately=True
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebalanceSlotsInGlobalReplicationGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRebalanceSlotsInGlobalReplicationGroupRequest](amazon_elasticache/models/action_rebalance_slots_in_global_replication_group_request.py) \| [ActionRebalanceSlotsInGlobalReplicationGroupRequestDict](amazon_elasticache/models/action_rebalance_slots_in_global_replication_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [RebalanceSlotsInGlobalReplicationGroupErrorBody](amazon_elasticache/errors/rebalance_slots_in_global_replication_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RebalanceSlotsInGlobalReplicationGroupErrorBody](amazon_elasticache/errors/rebalance_slots_in_global_replication_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reboot_cache_cluster(body: ActionRebootCacheClusterRequest | ActionRebootCacheClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RebootCacheClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reboots some, or all, of the cache nodes within a provisioned cluster. This operation applies any modified cache parameter groups to the cluster. The reboot operation takes place as soon as possible, and results in a momentary outage to the cluster. During the reboot, the cluster status is set to REBOOTING. The reboot causes the contents of the cache (for each cache node being rebooted) to be lost. When the reboot is complete, a cluster event is created. Rebooting a cluster is currently supported on Memcached, Valkey and Redis OSS (cluster mode disabled) clusters. Rebooting is not supported on Valkey or Redis OSS (cluster mode enabled) clusters. If you make changes to parameters that require a Valkey or Redis OSS (cluster mode enabled) cluster reboot for the changes to be applied, see Rebooting a Cluster for an alternate process.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reboot_cache_cluster(
    ActionRebootCacheClusterRequest(
        cache_cluster_id="some example string", cache_node_ids_to_reboot=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootCacheClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reboot_cache_cluster(
    ActionRebootCacheClusterRequest(
        cache_cluster_id="some example string", cache_node_ids_to_reboot=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootCacheClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRebootCacheClusterRequest](amazon_elasticache/models/action_reboot_cache_cluster_request.py) \| [ActionRebootCacheClusterRequestDict](amazon_elasticache/models/action_reboot_cache_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [RebootCacheClusterErrorBody](amazon_elasticache/errors/reboot_cache_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RebootCacheClusterErrorBody](amazon_elasticache/errors/reboot_cache_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def revoke_cache_security_group_ingress(body: ActionRevokeCacheSecurityGroupIngressRequest | ActionRevokeCacheSecurityGroupIngressRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RevokeCacheSecurityGroupIngressErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revokes ingress from a cache security group. Use this operation to disallow access from an Amazon EC2 security group that had been previously authorized.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.revoke_cache_security_group_ingress(
    ActionRevokeCacheSecurityGroupIngressRequest(
        cache_security_group_name="some example string",
        ec2_security_group_name="some example string",
        ec2_security_group_owner_id="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeCacheSecurityGroupIngressErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.revoke_cache_security_group_ingress(
    ActionRevokeCacheSecurityGroupIngressRequest(
        cache_security_group_name="some example string",
        ec2_security_group_name="some example string",
        ec2_security_group_owner_id="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeCacheSecurityGroupIngressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRevokeCacheSecurityGroupIngressRequest](amazon_elasticache/models/action_revoke_cache_security_group_ingress_request.py) \| [ActionRevokeCacheSecurityGroupIngressRequestDict](amazon_elasticache/models/action_revoke_cache_security_group_ingress_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [RevokeCacheSecurityGroupIngressErrorBody](amazon_elasticache/errors/revoke_cache_security_group_ingress_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RevokeCacheSecurityGroupIngressErrorBody](amazon_elasticache/errors/revoke_cache_security_group_ingress_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_failover(body: ActionTestFailoverRequest | ActionTestFailoverRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TestFailoverErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents the input of a TestFailover operation which tests automatic failover on a specified node group (called shard in the console) in a replication group (called cluster in the console). This API is designed for testing the behavior of your application in case of ElastiCache failover. It is not designed to be an operational tool for initiating a failover to overcome a problem you may have with the cluster. Moreover, in certain conditions such as large-scale operational events, Amazon may block this API. Note the following A customer can use this operation to test automatic failover on up to 15 shards (called node groups in the ElastiCache API and Amazon CLI) in any rolling 24-hour period. If calling this operation on shards in different clusters (called replication groups in the API and CLI), the calls can be made concurrently. If calling this operation multiple times on different shards in the same Valkey or Redis OSS (cluster mode enabled) replication group, the first node replacement must complete before a subsequent call can be made. To determine whether the node replacement is complete you can check Events using the Amazon ElastiCache console, the Amazon CLI, or the Elast

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.test_failover(
    ActionTestFailoverRequest(replication_group_id="some example string", node_group_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestFailoverErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.test_failover(
    ActionTestFailoverRequest(replication_group_id="some example string", node_group_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestFailoverErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionTestFailoverRequest](amazon_elasticache/models/action_test_failover_request.py) \| [ActionTestFailoverRequestDict](amazon_elasticache/models/action_test_failover_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [TestFailoverErrorBody](amazon_elasticache/errors/test_failover_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TestFailoverErrorBody](amazon_elasticache/errors/test_failover_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ServerlessCacheApi

> Source: [ServerlessCacheApi](amazon_elasticache/apis/serverless_cache_api.py)

<details>
<summary><code>def create_serverless_cache(body: ActionCreateServerlessCacheRequest | ActionCreateServerlessCacheRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateServerlessCacheErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a serverless cache.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.serverless_cache_api.with_raw_response.create_serverless_cache(
    ActionCreateServerlessCacheRequest(serverless_cache_name="some example string", engine="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServerlessCacheErrorBody
```

**Async**

```python
result = await async_client.serverless_cache_api.with_raw_response.create_serverless_cache(
    ActionCreateServerlessCacheRequest(serverless_cache_name="some example string", engine="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServerlessCacheErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateServerlessCacheRequest](amazon_elasticache/models/action_create_serverless_cache_request.py) \| [ActionCreateServerlessCacheRequestDict](amazon_elasticache/models/action_create_serverless_cache_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CreateServerlessCacheErrorBody](amazon_elasticache/errors/create_serverless_cache_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateServerlessCacheErrorBody](amazon_elasticache/errors/create_serverless_cache_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 408 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_serverless_cache(body: ActionDeleteServerlessCacheRequest | ActionDeleteServerlessCacheRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteServerlessCacheErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified existing serverless cache. CreateServerlessCacheSnapshot permission is required to create a final snapshot. Without this permission, the API call will fail with an Access Denied exception.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.serverless_cache_api.with_raw_response.delete_serverless_cache(
    ActionDeleteServerlessCacheRequest(serverless_cache_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServerlessCacheErrorBody
```

**Async**

```python
result = await async_client.serverless_cache_api.with_raw_response.delete_serverless_cache(
    ActionDeleteServerlessCacheRequest(serverless_cache_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServerlessCacheErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteServerlessCacheRequest](amazon_elasticache/models/action_delete_serverless_cache_request.py) \| [ActionDeleteServerlessCacheRequestDict](amazon_elasticache/models/action_delete_serverless_cache_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DeleteServerlessCacheErrorBody](amazon_elasticache/errors/delete_serverless_cache_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteServerlessCacheErrorBody](amazon_elasticache/errors/delete_serverless_cache_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 408 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_serverless_caches(body: ActionDescribeServerlessCachesRequest | ActionDescribeServerlessCachesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeServerlessCachesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific serverless cache. If no identifier is specified, then the API returns information on all the serverless caches belonging to this Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.serverless_cache_api.with_raw_response.describe_serverless_caches(
    ActionDescribeServerlessCachesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServerlessCachesErrorBody
```

**Async**

```python
result = await async_client.serverless_cache_api.with_raw_response.describe_serverless_caches(
    ActionDescribeServerlessCachesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServerlessCachesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeServerlessCachesRequest](amazon_elasticache/models/action_describe_serverless_caches_request.py) \| [ActionDescribeServerlessCachesRequestDict](amazon_elasticache/models/action_describe_serverless_caches_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeServerlessCachesErrorBody](amazon_elasticache/errors/describe_serverless_caches_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeServerlessCachesErrorBody](amazon_elasticache/errors/describe_serverless_caches_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_serverless_cache(body: ActionModifyServerlessCacheRequest | ActionModifyServerlessCacheRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyServerlessCacheErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API modifies the attributes of a serverless cache.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.serverless_cache_api.with_raw_response.modify_serverless_cache(
    ActionModifyServerlessCacheRequest(serverless_cache_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyServerlessCacheErrorBody
```

**Async**

```python
result = await async_client.serverless_cache_api.with_raw_response.modify_serverless_cache(
    ActionModifyServerlessCacheRequest(serverless_cache_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyServerlessCacheErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyServerlessCacheRequest](amazon_elasticache/models/action_modify_serverless_cache_request.py) \| [ActionModifyServerlessCacheRequestDict](amazon_elasticache/models/action_modify_serverless_cache_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [ModifyServerlessCacheErrorBody](amazon_elasticache/errors/modify_serverless_cache_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyServerlessCacheErrorBody](amazon_elasticache/errors/modify_serverless_cache_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 408 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ServerlessCacheSnapshotApi

> Source: [ServerlessCacheSnapshotApi](amazon_elasticache/apis/serverless_cache_snapshot_api.py)

<details>
<summary><code>def create_serverless_cache_snapshot(body: ActionCreateServerlessCacheSnapshotRequest | ActionCreateServerlessCacheSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateServerlessCacheSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API creates a copy of an entire ServerlessCache at a specific moment in time. Available for Valkey, Redis OSS and Serverless Memcached only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.serverless_cache_snapshot_api.with_raw_response.create_serverless_cache_snapshot(
    ActionCreateServerlessCacheSnapshotRequest(
        serverless_cache_snapshot_name="some example string", serverless_cache_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServerlessCacheSnapshotErrorBody
```

**Async**

```python
result = await async_client.serverless_cache_snapshot_api.with_raw_response.create_serverless_cache_snapshot(
    ActionCreateServerlessCacheSnapshotRequest(
        serverless_cache_snapshot_name="some example string", serverless_cache_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServerlessCacheSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateServerlessCacheSnapshotRequest](amazon_elasticache/models/action_create_serverless_cache_snapshot_request.py) \| [ActionCreateServerlessCacheSnapshotRequestDict](amazon_elasticache/models/action_create_serverless_cache_snapshot_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CreateServerlessCacheSnapshotErrorBody](amazon_elasticache/errors/create_serverless_cache_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateServerlessCacheSnapshotErrorBody](amazon_elasticache/errors/create_serverless_cache_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_serverless_cache_snapshot(body: ActionDeleteServerlessCacheSnapshotRequest | ActionDeleteServerlessCacheSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteServerlessCacheSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing serverless cache snapshot. Available for Valkey, Redis OSS and Serverless Memcached only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.serverless_cache_snapshot_api.with_raw_response.delete_serverless_cache_snapshot(
    ActionDeleteServerlessCacheSnapshotRequest(serverless_cache_snapshot_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServerlessCacheSnapshotErrorBody
```

**Async**

```python
result = await async_client.serverless_cache_snapshot_api.with_raw_response.delete_serverless_cache_snapshot(
    ActionDeleteServerlessCacheSnapshotRequest(serverless_cache_snapshot_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServerlessCacheSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteServerlessCacheSnapshotRequest](amazon_elasticache/models/action_delete_serverless_cache_snapshot_request.py) \| [ActionDeleteServerlessCacheSnapshotRequestDict](amazon_elasticache/models/action_delete_serverless_cache_snapshot_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DeleteServerlessCacheSnapshotErrorBody](amazon_elasticache/errors/delete_serverless_cache_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteServerlessCacheSnapshotErrorBody](amazon_elasticache/errors/delete_serverless_cache_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_serverless_cache_snapshots(body: ActionDescribeServerlessCacheSnapshotsRequest | ActionDescribeServerlessCacheSnapshotsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeServerlessCacheSnapshotsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about serverless cache snapshots. By default, this API lists all of the customer’s serverless cache snapshots. It can also describe a single serverless cache snapshot, or the snapshots associated with a particular serverless cache. Available for Valkey, Redis OSS and Serverless Memcached only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.serverless_cache_snapshot_api.with_raw_response.describe_serverless_cache_snapshots(
    ActionDescribeServerlessCacheSnapshotsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServerlessCacheSnapshotsErrorBody
```

**Async**

```python
result = await async_client.serverless_cache_snapshot_api.with_raw_response.describe_serverless_cache_snapshots(
    ActionDescribeServerlessCacheSnapshotsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServerlessCacheSnapshotsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeServerlessCacheSnapshotsRequest](amazon_elasticache/models/action_describe_serverless_cache_snapshots_request.py) \| [ActionDescribeServerlessCacheSnapshotsRequestDict](amazon_elasticache/models/action_describe_serverless_cache_snapshots_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeServerlessCacheSnapshotsErrorBody](amazon_elasticache/errors/describe_serverless_cache_snapshots_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeServerlessCacheSnapshotsErrorBody](amazon_elasticache/errors/describe_serverless_cache_snapshots_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_serverless_cache_snapshot(body: ActionExportServerlessCacheSnapshotRequest | ActionExportServerlessCacheSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportServerlessCacheSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the functionality to export the serverless cache snapshot data to Amazon S3. Available for Valkey and Redis OSS only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.serverless_cache_snapshot_api.with_raw_response.export_serverless_cache_snapshot(
    ActionExportServerlessCacheSnapshotRequest(
        serverless_cache_snapshot_name="some example string", s3_bucket_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportServerlessCacheSnapshotErrorBody
```

**Async**

```python
result = await async_client.serverless_cache_snapshot_api.with_raw_response.export_serverless_cache_snapshot(
    ActionExportServerlessCacheSnapshotRequest(
        serverless_cache_snapshot_name="some example string", s3_bucket_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportServerlessCacheSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionExportServerlessCacheSnapshotRequest](amazon_elasticache/models/action_export_serverless_cache_snapshot_request.py) \| [ActionExportServerlessCacheSnapshotRequestDict](amazon_elasticache/models/action_export_serverless_cache_snapshot_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [ExportServerlessCacheSnapshotErrorBody](amazon_elasticache/errors/export_serverless_cache_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportServerlessCacheSnapshotErrorBody](amazon_elasticache/errors/export_serverless_cache_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SnapshotApi

> Source: [SnapshotApi](amazon_elasticache/apis/snapshot_api.py)

<details>
<summary><code>def create_snapshot(body: ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a copy of an entire cluster or replication group at a specific moment in time. This operation is valid for Valkey or Redis OSS only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshot_api.with_raw_response.create_snapshot(
    ActionCreateSnapshotRequest(snapshot_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSnapshotErrorBody
```

**Async**

```python
result = await async_client.snapshot_api.with_raw_response.create_snapshot(
    ActionCreateSnapshotRequest(snapshot_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateSnapshotRequest](amazon_elasticache/models/action_create_snapshot_request.py) \| [ActionCreateSnapshotRequestDict](amazon_elasticache/models/action_create_snapshot_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CreateSnapshotErrorBody](amazon_elasticache/errors/create_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateSnapshotErrorBody](amazon_elasticache/errors/create_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_snapshot(body: ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing snapshot. When you receive a successful response from this operation, ElastiCache immediately begins deleting the snapshot; you cannot cancel or revert this operation. This operation is valid for Valkey or Redis OSS only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshot_api.with_raw_response.delete_snapshot(
    ActionDeleteSnapshotRequest(snapshot_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSnapshotErrorBody
```

**Async**

```python
result = await async_client.snapshot_api.with_raw_response.delete_snapshot(
    ActionDeleteSnapshotRequest(snapshot_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteSnapshotRequest](amazon_elasticache/models/action_delete_snapshot_request.py) \| [ActionDeleteSnapshotRequestDict](amazon_elasticache/models/action_delete_snapshot_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DeleteSnapshotErrorBody](amazon_elasticache/errors/delete_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSnapshotErrorBody](amazon_elasticache/errors/delete_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_snapshots(body: ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeSnapshotsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about cluster or replication group snapshots. By default, DescribeSnapshots lists all of your snapshots; it can optionally describe a single snapshot, or just the snapshots associated with a particular cache cluster. This operation is valid for Valkey or Redis OSS only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshot_api.with_raw_response.describe_snapshots(ActionDescribeSnapshotsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSnapshotsErrorBody
```

**Async**

```python
result = await async_client.snapshot_api.with_raw_response.describe_snapshots(ActionDescribeSnapshotsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSnapshotsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeSnapshotsRequest](amazon_elasticache/models/action_describe_snapshots_request.py) \| [ActionDescribeSnapshotsRequestDict](amazon_elasticache/models/action_describe_snapshots_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeSnapshotsErrorBody](amazon_elasticache/errors/describe_snapshots_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeSnapshotsErrorBody](amazon_elasticache/errors/describe_snapshots_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TagApi

> Source: [TagApi](amazon_elasticache/apis/tag_api.py)

<details>
<summary><code>def add_tags_to_resource(body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddTagsToResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A tag is a key-value pair where the key and value are case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When you add or remove tags on replication groups, those actions will be replicated to all nodes in the replication group. For more information, see Resource-level permissions. For example, you can use cost-allocation tags to your ElastiCache resources, Amazon generates a cost allocation report as a comma-separated value (CSV) file with your usage and costs aggregated by your tags. You can apply tags that represent business categories (such as cost centers, application names, or owners) to organize your costs across multiple services. For more information, see Using Cost Allocation Tags in Amazon ElastiCache in the ElastiCache User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.add_tags_to_resource(
    ActionAddTagsToResourceRequest(resource_name="some example string", tags=[TagModel()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsToResourceErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.add_tags_to_resource(
    ActionAddTagsToResourceRequest(resource_name="some example string", tags=[TagModel()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsToResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAddTagsToResourceRequest](amazon_elasticache/models/action_add_tags_to_resource_request.py) \| [ActionAddTagsToResourceRequestDict](amazon_elasticache/models/action_add_tags_to_resource_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [AddTagsToResourceErrorBody](amazon_elasticache/errors/add_tags_to_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddTagsToResourceErrorBody](amazon_elasticache/errors/add_tags_to_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all tags currently on a named resource. A tag is a key-value pair where the key and value are case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When you add or remove tags on replication groups, those actions will be replicated to all nodes in the replication group. For more information, see Resource-level permissions. If the cluster is not in the available state, ListTagsForResource returns an error.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.list_tags_for_resource(
    ActionListTagsForResourceRequest(resource_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.list_tags_for_resource(
    ActionListTagsForResourceRequest(resource_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListTagsForResourceRequest](amazon_elasticache/models/action_list_tags_for_resource_request.py) \| [ActionListTagsForResourceRequestDict](amazon_elasticache/models/action_list_tags_for_resource_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_elasticache/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_elasticache/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_tags_from_resource(body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveTagsFromResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the tags identified by the TagKeys list from the named resource. A tag is a key-value pair where the key and value are case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When you add or remove tags on replication groups, those actions will be replicated to all nodes in the replication group. For more information, see Resource-level permissions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.remove_tags_from_resource(
    ActionRemoveTagsFromResourceRequest(resource_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsFromResourceErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.remove_tags_from_resource(
    ActionRemoveTagsFromResourceRequest(resource_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsFromResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveTagsFromResourceRequest](amazon_elasticache/models/action_remove_tags_from_resource_request.py) \| [ActionRemoveTagsFromResourceRequestDict](amazon_elasticache/models/action_remove_tags_from_resource_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [RemoveTagsFromResourceErrorBody](amazon_elasticache/errors/remove_tags_from_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveTagsFromResourceErrorBody](amazon_elasticache/errors/remove_tags_from_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UpdateActionApi

> Source: [UpdateActionApi](amazon_elasticache/apis/update_action_api.py)

<details>
<summary><code>def batch_apply_update_action(body: ActionBatchApplyUpdateActionRequest | ActionBatchApplyUpdateActionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchApplyUpdateActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Apply the service update. For more information on service updates and applying them, see Applying Service Updates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.update_action_api.with_raw_response.batch_apply_update_action(
    ActionBatchApplyUpdateActionRequest(service_update_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchApplyUpdateActionErrorBody
```

**Async**

```python
result = await async_client.update_action_api.with_raw_response.batch_apply_update_action(
    ActionBatchApplyUpdateActionRequest(service_update_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchApplyUpdateActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionBatchApplyUpdateActionRequest](amazon_elasticache/models/action_batch_apply_update_action_request.py) \| [ActionBatchApplyUpdateActionRequestDict](amazon_elasticache/models/action_batch_apply_update_action_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [BatchApplyUpdateActionErrorBody](amazon_elasticache/errors/batch_apply_update_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchApplyUpdateActionErrorBody](amazon_elasticache/errors/batch_apply_update_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_stop_update_action(body: ActionBatchStopUpdateActionRequest | ActionBatchStopUpdateActionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchStopUpdateActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stop the service update. For more information on service updates and stopping them, see Stopping Service Updates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.update_action_api.with_raw_response.batch_stop_update_action(
    ActionBatchStopUpdateActionRequest(service_update_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchStopUpdateActionErrorBody
```

**Async**

```python
result = await async_client.update_action_api.with_raw_response.batch_stop_update_action(
    ActionBatchStopUpdateActionRequest(service_update_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchStopUpdateActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionBatchStopUpdateActionRequest](amazon_elasticache/models/action_batch_stop_update_action_request.py) \| [ActionBatchStopUpdateActionRequestDict](amazon_elasticache/models/action_batch_stop_update_action_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [BatchStopUpdateActionErrorBody](amazon_elasticache/errors/batch_stop_update_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchStopUpdateActionErrorBody](amazon_elasticache/errors/batch_stop_update_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_update_actions(body: ActionDescribeUpdateActionsRequest | ActionDescribeUpdateActionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeUpdateActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details of the update actions

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.update_action_api.with_raw_response.describe_update_actions(ActionDescribeUpdateActionsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUpdateActionsErrorBody
```

**Async**

```python
result = await async_client.update_action_api.with_raw_response.describe_update_actions(
    ActionDescribeUpdateActionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUpdateActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeUpdateActionsRequest](amazon_elasticache/models/action_describe_update_actions_request.py) \| [ActionDescribeUpdateActionsRequestDict](amazon_elasticache/models/action_describe_update_actions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeUpdateActionsErrorBody](amazon_elasticache/errors/describe_update_actions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeUpdateActionsErrorBody](amazon_elasticache/errors/describe_update_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UserApi

> Source: [UserApi](amazon_elasticache/apis/user_api.py)

<details>
<summary><code>def create_user(body: ActionCreateUserRequest | ActionCreateUserRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user. For more information, see Using Role Based Access Control (RBAC).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_api.with_raw_response.create_user(
    ActionCreateUserRequest(
        user_id="some example string",
        user_name="some example string",
        engine="some example string",
        access_string="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserErrorBody
```

**Async**

```python
result = await async_client.user_api.with_raw_response.create_user(
    ActionCreateUserRequest(
        user_id="some example string",
        user_name="some example string",
        engine="some example string",
        access_string="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateUserRequest](amazon_elasticache/models/action_create_user_request.py) \| [ActionCreateUserRequestDict](amazon_elasticache/models/action_create_user_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CreateUserErrorBody](amazon_elasticache/errors/create_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateUserErrorBody](amazon_elasticache/errors/create_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user(body: ActionDeleteUserRequest | ActionDeleteUserRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user. The user will be removed from all user groups and in turn removed from all replication groups. For more information, see Using Role Based Access Control (RBAC).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_api.with_raw_response.delete_user(ActionDeleteUserRequest(user_id="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserErrorBody
```

**Async**

```python
result = await async_client.user_api.with_raw_response.delete_user(
    ActionDeleteUserRequest(user_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteUserRequest](amazon_elasticache/models/action_delete_user_request.py) \| [ActionDeleteUserRequestDict](amazon_elasticache/models/action_delete_user_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DeleteUserErrorBody](amazon_elasticache/errors/delete_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUserErrorBody](amazon_elasticache/errors/delete_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_users(body: ActionDescribeUsersRequest | ActionDescribeUsersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeUsersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of users.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_api.with_raw_response.describe_users(ActionDescribeUsersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUsersErrorBody
```

**Async**

```python
result = await async_client.user_api.with_raw_response.describe_users(ActionDescribeUsersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUsersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeUsersRequest](amazon_elasticache/models/action_describe_users_request.py) \| [ActionDescribeUsersRequestDict](amazon_elasticache/models/action_describe_users_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeUsersErrorBody](amazon_elasticache/errors/describe_users_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeUsersErrorBody](amazon_elasticache/errors/describe_users_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_user(body: ActionModifyUserRequest | ActionModifyUserRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes user password(s) and/or access string.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_api.with_raw_response.modify_user(ActionModifyUserRequest(user_id="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyUserErrorBody
```

**Async**

```python
result = await async_client.user_api.with_raw_response.modify_user(
    ActionModifyUserRequest(user_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyUserRequest](amazon_elasticache/models/action_modify_user_request.py) \| [ActionModifyUserRequestDict](amazon_elasticache/models/action_modify_user_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [ModifyUserErrorBody](amazon_elasticache/errors/modify_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyUserErrorBody](amazon_elasticache/errors/modify_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UserGroupApi

> Source: [UserGroupApi](amazon_elasticache/apis/user_group_api.py)

<details>
<summary><code>def create_user_group(body: ActionCreateUserGroupRequest | ActionCreateUserGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateUserGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user group. For more information, see Using Role Based Access Control (RBAC)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_group_api.with_raw_response.create_user_group(
    ActionCreateUserGroupRequest(user_group_id="some example string", engine="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserGroupErrorBody
```

**Async**

```python
result = await async_client.user_group_api.with_raw_response.create_user_group(
    ActionCreateUserGroupRequest(user_group_id="some example string", engine="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateUserGroupRequest](amazon_elasticache/models/action_create_user_group_request.py) \| [ActionCreateUserGroupRequestDict](amazon_elasticache/models/action_create_user_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [CreateUserGroupErrorBody](amazon_elasticache/errors/create_user_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateUserGroupErrorBody](amazon_elasticache/errors/create_user_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user_group(body: ActionDeleteUserGroupRequest | ActionDeleteUserGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUserGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user group. The user group must first be disassociated from the replication group before it can be deleted. For more information, see Using Role Based Access Control (RBAC).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_group_api.with_raw_response.delete_user_group(
    ActionDeleteUserGroupRequest(user_group_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserGroupErrorBody
```

**Async**

```python
result = await async_client.user_group_api.with_raw_response.delete_user_group(
    ActionDeleteUserGroupRequest(user_group_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteUserGroupRequest](amazon_elasticache/models/action_delete_user_group_request.py) \| [ActionDeleteUserGroupRequestDict](amazon_elasticache/models/action_delete_user_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DeleteUserGroupErrorBody](amazon_elasticache/errors/delete_user_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUserGroupErrorBody](amazon_elasticache/errors/delete_user_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_user_groups(body: ActionDescribeUserGroupsRequest | ActionDescribeUserGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeUserGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of user groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_group_api.with_raw_response.describe_user_groups(ActionDescribeUserGroupsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUserGroupsErrorBody
```

**Async**

```python
result = await async_client.user_group_api.with_raw_response.describe_user_groups(ActionDescribeUserGroupsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUserGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeUserGroupsRequest](amazon_elasticache/models/action_describe_user_groups_request.py) \| [ActionDescribeUserGroupsRequestDict](amazon_elasticache/models/action_describe_user_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [DescribeUserGroupsErrorBody](amazon_elasticache/errors/describe_user_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeUserGroupsErrorBody](amazon_elasticache/errors/describe_user_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_user_group(body: ActionModifyUserGroupRequest | ActionModifyUserGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyUserGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the list of users that belong to the user group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_group_api.with_raw_response.modify_user_group(
    ActionModifyUserGroupRequest(user_group_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyUserGroupErrorBody
```

**Async**

```python
result = await async_client.user_group_api.with_raw_response.modify_user_group(
    ActionModifyUserGroupRequest(user_group_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyUserGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyUserGroupRequest](amazon_elasticache/models/action_modify_user_group_request.py) \| [ActionModifyUserGroupRequestDict](amazon_elasticache/models/action_modify_user_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elasticache/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elasticache/core/results.py)&#91;None, [ModifyUserGroupErrorBody](amazon_elasticache/errors/modify_user_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyUserGroupErrorBody](amazon_elasticache/errors/modify_user_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_elasticache/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elasticache/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

