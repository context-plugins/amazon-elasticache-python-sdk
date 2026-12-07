<!-- Generated file — do not edit; regenerated with the SDK. -->

# ServerlessCacheApi — operations

Accessor: `client.serverless_cache_api` · Source: `amazon_elasticache/apis/serverless_cache_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.serverless_cache_api.create_serverless_cache

- **Route**: `POST /?Action=CreateServerlessCache`
- **Auth**: `sigv4`
- **Signature**: `def create_serverless_cache(body: ActionCreateServerlessCacheRequest | ActionCreateServerlessCacheRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateServerlessCacheErrorBody]`
- **Error**: `CreateServerlessCacheErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 408, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateServerlessCacheRequest` | `amazon_elasticache/models/action_create_serverless_cache_request.py` |
| `ActionCreateServerlessCacheRequestDict` | `amazon_elasticache/models/action_create_serverless_cache_request.py` |
| `CreateServerlessCacheErrorBody` | `amazon_elasticache/errors/create_serverless_cache_error.py` |

### client.serverless_cache_api.delete_serverless_cache

- **Route**: `POST /?Action=DeleteServerlessCache`
- **Auth**: `sigv4`
- **Signature**: `def delete_serverless_cache(body: ActionDeleteServerlessCacheRequest | ActionDeleteServerlessCacheRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteServerlessCacheErrorBody]`
- **Error**: `DeleteServerlessCacheErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 408, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteServerlessCacheRequest` | `amazon_elasticache/models/action_delete_serverless_cache_request.py` |
| `ActionDeleteServerlessCacheRequestDict` | `amazon_elasticache/models/action_delete_serverless_cache_request.py` |
| `DeleteServerlessCacheErrorBody` | `amazon_elasticache/errors/delete_serverless_cache_error.py` |

### client.serverless_cache_api.describe_serverless_caches

- **Route**: `POST /?Action=DescribeServerlessCaches`
- **Auth**: `sigv4`
- **Signature**: `def describe_serverless_caches(body: ActionDescribeServerlessCachesRequest | ActionDescribeServerlessCachesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeServerlessCachesErrorBody]`
- **Error**: `DescribeServerlessCachesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeServerlessCachesRequest` | `amazon_elasticache/models/action_describe_serverless_caches_request.py` |
| `ActionDescribeServerlessCachesRequestDict` | `amazon_elasticache/models/action_describe_serverless_caches_request.py` |
| `DescribeServerlessCachesErrorBody` | `amazon_elasticache/errors/describe_serverless_caches_error.py` |

### client.serverless_cache_api.modify_serverless_cache

- **Route**: `POST /?Action=ModifyServerlessCache`
- **Auth**: `sigv4`
- **Signature**: `def modify_serverless_cache(body: ActionModifyServerlessCacheRequest | ActionModifyServerlessCacheRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyServerlessCacheErrorBody]`
- **Error**: `ModifyServerlessCacheErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 408, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyServerlessCacheRequest` | `amazon_elasticache/models/action_modify_serverless_cache_request.py` |
| `ActionModifyServerlessCacheRequestDict` | `amazon_elasticache/models/action_modify_serverless_cache_request.py` |
| `ModifyServerlessCacheErrorBody` | `amazon_elasticache/errors/modify_serverless_cache_error.py` |

