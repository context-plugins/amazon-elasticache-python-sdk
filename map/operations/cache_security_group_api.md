<!-- Generated file — do not edit; regenerated with the SDK. -->

# CacheSecurityGroupApi — operations

Accessor: `client.cache_security_group_api` · Source: `amazon_elasticache/apis/cache_security_group_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cache_security_group_api.create_cache_security_group

- **Route**: `POST /?Action=CreateCacheSecurityGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_cache_security_group(body: ActionCreateCacheSecurityGroupRequest | ActionCreateCacheSecurityGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCacheSecurityGroupErrorBody]`
- **Error**: `CreateCacheSecurityGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateCacheSecurityGroupRequest` | `amazon_elasticache/models/action_create_cache_security_group_request.py` |
| `ActionCreateCacheSecurityGroupRequestDict` | `amazon_elasticache/models/action_create_cache_security_group_request.py` |
| `CreateCacheSecurityGroupErrorBody` | `amazon_elasticache/errors/create_cache_security_group_error.py` |

### client.cache_security_group_api.delete_cache_security_group

- **Route**: `POST /?Action=DeleteCacheSecurityGroup`
- **Auth**: `sigv4`
- **Signature**: `def delete_cache_security_group(body: ActionDeleteCacheSecurityGroupRequest | ActionDeleteCacheSecurityGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCacheSecurityGroupErrorBody]`
- **Error**: `DeleteCacheSecurityGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteCacheSecurityGroupRequest` | `amazon_elasticache/models/action_delete_cache_security_group_request.py` |
| `ActionDeleteCacheSecurityGroupRequestDict` | `amazon_elasticache/models/action_delete_cache_security_group_request.py` |
| `DeleteCacheSecurityGroupErrorBody` | `amazon_elasticache/errors/delete_cache_security_group_error.py` |

### client.cache_security_group_api.describe_cache_security_groups

- **Route**: `POST /?Action=DescribeCacheSecurityGroups`
- **Auth**: `sigv4`
- **Signature**: `def describe_cache_security_groups(body: ActionDescribeCacheSecurityGroupsRequest | ActionDescribeCacheSecurityGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCacheSecurityGroupsErrorBody]`
- **Error**: `DescribeCacheSecurityGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeCacheSecurityGroupsRequest` | `amazon_elasticache/models/action_describe_cache_security_groups_request.py` |
| `ActionDescribeCacheSecurityGroupsRequestDict` | `amazon_elasticache/models/action_describe_cache_security_groups_request.py` |
| `DescribeCacheSecurityGroupsErrorBody` | `amazon_elasticache/errors/describe_cache_security_groups_error.py` |

