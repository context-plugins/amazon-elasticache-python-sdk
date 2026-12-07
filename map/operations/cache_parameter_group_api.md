<!-- Generated file — do not edit; regenerated with the SDK. -->

# CacheParameterGroupApi — operations

Accessor: `client.cache_parameter_group_api` · Source: `amazon_elasticache/apis/cache_parameter_group_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cache_parameter_group_api.create_cache_parameter_group

- **Route**: `POST /?Action=CreateCacheParameterGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_cache_parameter_group(body: ActionCreateCacheParameterGroupRequest | ActionCreateCacheParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCacheParameterGroupErrorBody]`
- **Error**: `CreateCacheParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateCacheParameterGroupRequest` | `amazon_elasticache/models/action_create_cache_parameter_group_request.py` |
| `ActionCreateCacheParameterGroupRequestDict` | `amazon_elasticache/models/action_create_cache_parameter_group_request.py` |
| `CreateCacheParameterGroupErrorBody` | `amazon_elasticache/errors/create_cache_parameter_group_error.py` |

### client.cache_parameter_group_api.delete_cache_parameter_group

- **Route**: `POST /?Action=DeleteCacheParameterGroup`
- **Auth**: `sigv4`
- **Signature**: `def delete_cache_parameter_group(body: ActionDeleteCacheParameterGroupRequest | ActionDeleteCacheParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCacheParameterGroupErrorBody]`
- **Error**: `DeleteCacheParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteCacheParameterGroupRequest` | `amazon_elasticache/models/action_delete_cache_parameter_group_request.py` |
| `ActionDeleteCacheParameterGroupRequestDict` | `amazon_elasticache/models/action_delete_cache_parameter_group_request.py` |
| `DeleteCacheParameterGroupErrorBody` | `amazon_elasticache/errors/delete_cache_parameter_group_error.py` |

### client.cache_parameter_group_api.describe_cache_parameter_groups

- **Route**: `POST /?Action=DescribeCacheParameterGroups`
- **Auth**: `sigv4`
- **Signature**: `def describe_cache_parameter_groups(body: ActionDescribeCacheParameterGroupsRequest | ActionDescribeCacheParameterGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCacheParameterGroupsErrorBody]`
- **Error**: `DescribeCacheParameterGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeCacheParameterGroupsRequest` | `amazon_elasticache/models/action_describe_cache_parameter_groups_request.py` |
| `ActionDescribeCacheParameterGroupsRequestDict` | `amazon_elasticache/models/action_describe_cache_parameter_groups_request.py` |
| `DescribeCacheParameterGroupsErrorBody` | `amazon_elasticache/errors/describe_cache_parameter_groups_error.py` |

### client.cache_parameter_group_api.modify_cache_parameter_group

- **Route**: `POST /?Action=ModifyCacheParameterGroup`
- **Auth**: `sigv4`
- **Signature**: `def modify_cache_parameter_group(body: ActionModifyCacheParameterGroupRequest | ActionModifyCacheParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyCacheParameterGroupErrorBody]`
- **Error**: `ModifyCacheParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyCacheParameterGroupRequest` | `amazon_elasticache/models/action_modify_cache_parameter_group_request.py` |
| `ActionModifyCacheParameterGroupRequestDict` | `amazon_elasticache/models/action_modify_cache_parameter_group_request.py` |
| `ModifyCacheParameterGroupErrorBody` | `amazon_elasticache/errors/modify_cache_parameter_group_error.py` |

### client.cache_parameter_group_api.reset_cache_parameter_group

- **Route**: `POST /?Action=ResetCacheParameterGroup`
- **Auth**: `sigv4`
- **Signature**: `def reset_cache_parameter_group(body: ActionResetCacheParameterGroupRequest | ActionResetCacheParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResetCacheParameterGroupErrorBody]`
- **Error**: `ResetCacheParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionResetCacheParameterGroupRequest` | `amazon_elasticache/models/action_reset_cache_parameter_group_request.py` |
| `ActionResetCacheParameterGroupRequestDict` | `amazon_elasticache/models/action_reset_cache_parameter_group_request.py` |
| `ResetCacheParameterGroupErrorBody` | `amazon_elasticache/errors/reset_cache_parameter_group_error.py` |

