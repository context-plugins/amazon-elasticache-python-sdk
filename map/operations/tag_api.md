<!-- Generated file — do not edit; regenerated with the SDK. -->

# TagApi — operations

Accessor: `client.tag_api` · Source: `amazon_elasticache/apis/tag_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tag_api.add_tags_to_resource

- **Route**: `POST /?Action=AddTagsToResource`
- **Auth**: `sigv4`
- **Signature**: `def add_tags_to_resource(body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddTagsToResourceErrorBody]`
- **Error**: `AddTagsToResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAddTagsToResourceRequest` | `amazon_elasticache/models/action_add_tags_to_resource_request.py` |
| `ActionAddTagsToResourceRequestDict` | `amazon_elasticache/models/action_add_tags_to_resource_request.py` |
| `AddTagsToResourceErrorBody` | `amazon_elasticache/errors/add_tags_to_resource_error.py` |

### client.tag_api.list_tags_for_resource

- **Route**: `POST /?Action=ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListTagsForResourceRequest` | `amazon_elasticache/models/action_list_tags_for_resource_request.py` |
| `ActionListTagsForResourceRequestDict` | `amazon_elasticache/models/action_list_tags_for_resource_request.py` |
| `ListTagsForResourceErrorBody` | `amazon_elasticache/errors/list_tags_for_resource_error.py` |

### client.tag_api.remove_tags_from_resource

- **Route**: `POST /?Action=RemoveTagsFromResource`
- **Auth**: `sigv4`
- **Signature**: `def remove_tags_from_resource(body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTagsFromResourceErrorBody]`
- **Error**: `RemoveTagsFromResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveTagsFromResourceRequest` | `amazon_elasticache/models/action_remove_tags_from_resource_request.py` |
| `ActionRemoveTagsFromResourceRequestDict` | `amazon_elasticache/models/action_remove_tags_from_resource_request.py` |
| `RemoveTagsFromResourceErrorBody` | `amazon_elasticache/errors/remove_tags_from_resource_error.py` |

