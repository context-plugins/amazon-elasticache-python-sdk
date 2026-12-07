<!-- Generated file — do not edit; regenerated with the SDK. -->

# CacheSubnetGroupApi — operations

Accessor: `client.cache_subnet_group_api` · Source: `amazon_elasticache/apis/cache_subnet_group_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cache_subnet_group_api.create_cache_subnet_group

- **Route**: `POST /?Action=CreateCacheSubnetGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_cache_subnet_group(body: ActionCreateCacheSubnetGroupRequest | ActionCreateCacheSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCacheSubnetGroupErrorBody]`
- **Error**: `CreateCacheSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateCacheSubnetGroupRequest` | `amazon_elasticache/models/action_create_cache_subnet_group_request.py` |
| `ActionCreateCacheSubnetGroupRequestDict` | `amazon_elasticache/models/action_create_cache_subnet_group_request.py` |
| `CreateCacheSubnetGroupErrorBody` | `amazon_elasticache/errors/create_cache_subnet_group_error.py` |

### client.cache_subnet_group_api.delete_cache_subnet_group

- **Route**: `POST /?Action=DeleteCacheSubnetGroup`
- **Auth**: `sigv4`
- **Signature**: `def delete_cache_subnet_group(body: ActionDeleteCacheSubnetGroupRequest | ActionDeleteCacheSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCacheSubnetGroupErrorBody]`
- **Error**: `DeleteCacheSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteCacheSubnetGroupRequest` | `amazon_elasticache/models/action_delete_cache_subnet_group_request.py` |
| `ActionDeleteCacheSubnetGroupRequestDict` | `amazon_elasticache/models/action_delete_cache_subnet_group_request.py` |
| `DeleteCacheSubnetGroupErrorBody` | `amazon_elasticache/errors/delete_cache_subnet_group_error.py` |

### client.cache_subnet_group_api.describe_cache_subnet_groups

- **Route**: `POST /?Action=DescribeCacheSubnetGroups`
- **Auth**: `sigv4`
- **Signature**: `def describe_cache_subnet_groups(body: ActionDescribeCacheSubnetGroupsRequest | ActionDescribeCacheSubnetGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCacheSubnetGroupsErrorBody]`
- **Error**: `DescribeCacheSubnetGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeCacheSubnetGroupsRequest` | `amazon_elasticache/models/action_describe_cache_subnet_groups_request.py` |
| `ActionDescribeCacheSubnetGroupsRequestDict` | `amazon_elasticache/models/action_describe_cache_subnet_groups_request.py` |
| `DescribeCacheSubnetGroupsErrorBody` | `amazon_elasticache/errors/describe_cache_subnet_groups_error.py` |

### client.cache_subnet_group_api.modify_cache_subnet_group

- **Route**: `POST /?Action=ModifyCacheSubnetGroup`
- **Auth**: `sigv4`
- **Signature**: `def modify_cache_subnet_group(body: ActionModifyCacheSubnetGroupRequest | ActionModifyCacheSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyCacheSubnetGroupErrorBody]`
- **Error**: `ModifyCacheSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyCacheSubnetGroupRequest` | `amazon_elasticache/models/action_modify_cache_subnet_group_request.py` |
| `ActionModifyCacheSubnetGroupRequestDict` | `amazon_elasticache/models/action_modify_cache_subnet_group_request.py` |
| `ModifyCacheSubnetGroupErrorBody` | `amazon_elasticache/errors/modify_cache_subnet_group_error.py` |

