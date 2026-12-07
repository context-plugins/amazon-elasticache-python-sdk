<!-- Generated file — do not edit; regenerated with the SDK. -->

# GlobalReplicationGroupApi — operations

Accessor: `client.global_replication_group_api` · Source: `amazon_elasticache/apis/global_replication_group_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.global_replication_group_api.create_global_replication_group

- **Route**: `POST /?Action=CreateGlobalReplicationGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_global_replication_group(body: ActionCreateGlobalReplicationGroupRequest | ActionCreateGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGlobalReplicationGroupErrorBody]`
- **Error**: `CreateGlobalReplicationGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateGlobalReplicationGroupRequest` | `amazon_elasticache/models/action_create_global_replication_group_request.py` |
| `ActionCreateGlobalReplicationGroupRequestDict` | `amazon_elasticache/models/action_create_global_replication_group_request.py` |
| `CreateGlobalReplicationGroupErrorBody` | `amazon_elasticache/errors/create_global_replication_group_error.py` |

### client.global_replication_group_api.delete_global_replication_group

- **Route**: `POST /?Action=DeleteGlobalReplicationGroup`
- **Auth**: `sigv4`
- **Signature**: `def delete_global_replication_group(body: ActionDeleteGlobalReplicationGroupRequest | ActionDeleteGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteGlobalReplicationGroupErrorBody]`
- **Error**: `DeleteGlobalReplicationGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteGlobalReplicationGroupRequest` | `amazon_elasticache/models/action_delete_global_replication_group_request.py` |
| `ActionDeleteGlobalReplicationGroupRequestDict` | `amazon_elasticache/models/action_delete_global_replication_group_request.py` |
| `DeleteGlobalReplicationGroupErrorBody` | `amazon_elasticache/errors/delete_global_replication_group_error.py` |

### client.global_replication_group_api.describe_global_replication_groups

- **Route**: `POST /?Action=DescribeGlobalReplicationGroups`
- **Auth**: `sigv4`
- **Signature**: `def describe_global_replication_groups(body: ActionDescribeGlobalReplicationGroupsRequest | ActionDescribeGlobalReplicationGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGlobalReplicationGroupsErrorBody]`
- **Error**: `DescribeGlobalReplicationGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeGlobalReplicationGroupsRequest` | `amazon_elasticache/models/action_describe_global_replication_groups_request.py` |
| `ActionDescribeGlobalReplicationGroupsRequestDict` | `amazon_elasticache/models/action_describe_global_replication_groups_request.py` |
| `DescribeGlobalReplicationGroupsErrorBody` | `amazon_elasticache/errors/describe_global_replication_groups_error.py` |

### client.global_replication_group_api.disassociate_global_replication_group

- **Route**: `POST /?Action=DisassociateGlobalReplicationGroup`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_global_replication_group(body: ActionDisassociateGlobalReplicationGroupRequest | ActionDisassociateGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateGlobalReplicationGroupErrorBody]`
- **Error**: `DisassociateGlobalReplicationGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDisassociateGlobalReplicationGroupRequest` | `amazon_elasticache/models/action_disassociate_global_replication_group_request.py` |
| `ActionDisassociateGlobalReplicationGroupRequestDict` | `amazon_elasticache/models/action_disassociate_global_replication_group_request.py` |
| `DisassociateGlobalReplicationGroupErrorBody` | `amazon_elasticache/errors/disassociate_global_replication_group_error.py` |

### client.global_replication_group_api.modify_global_replication_group

- **Route**: `POST /?Action=ModifyGlobalReplicationGroup`
- **Auth**: `sigv4`
- **Signature**: `def modify_global_replication_group(body: ActionModifyGlobalReplicationGroupRequest | ActionModifyGlobalReplicationGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyGlobalReplicationGroupErrorBody]`
- **Error**: `ModifyGlobalReplicationGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyGlobalReplicationGroupRequest` | `amazon_elasticache/models/action_modify_global_replication_group_request.py` |
| `ActionModifyGlobalReplicationGroupRequestDict` | `amazon_elasticache/models/action_modify_global_replication_group_request.py` |
| `ModifyGlobalReplicationGroupErrorBody` | `amazon_elasticache/errors/modify_global_replication_group_error.py` |

