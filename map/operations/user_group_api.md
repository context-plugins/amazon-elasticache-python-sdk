<!-- Generated file — do not edit; regenerated with the SDK. -->

# UserGroupApi — operations

Accessor: `client.user_group_api` · Source: `amazon_elasticache/apis/user_group_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.user_group_api.create_user_group

- **Route**: `POST /?Action=CreateUserGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_user_group(body: ActionCreateUserGroupRequest | ActionCreateUserGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateUserGroupErrorBody]`
- **Error**: `CreateUserGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateUserGroupRequest` | `amazon_elasticache/models/action_create_user_group_request.py` |
| `ActionCreateUserGroupRequestDict` | `amazon_elasticache/models/action_create_user_group_request.py` |
| `CreateUserGroupErrorBody` | `amazon_elasticache/errors/create_user_group_error.py` |

### client.user_group_api.delete_user_group

- **Route**: `POST /?Action=DeleteUserGroup`
- **Auth**: `sigv4`
- **Signature**: `def delete_user_group(body: ActionDeleteUserGroupRequest | ActionDeleteUserGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserGroupErrorBody]`
- **Error**: `DeleteUserGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteUserGroupRequest` | `amazon_elasticache/models/action_delete_user_group_request.py` |
| `ActionDeleteUserGroupRequestDict` | `amazon_elasticache/models/action_delete_user_group_request.py` |
| `DeleteUserGroupErrorBody` | `amazon_elasticache/errors/delete_user_group_error.py` |

### client.user_group_api.describe_user_groups

- **Route**: `POST /?Action=DescribeUserGroups`
- **Auth**: `sigv4`
- **Signature**: `def describe_user_groups(body: ActionDescribeUserGroupsRequest | ActionDescribeUserGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeUserGroupsErrorBody]`
- **Error**: `DescribeUserGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeUserGroupsRequest` | `amazon_elasticache/models/action_describe_user_groups_request.py` |
| `ActionDescribeUserGroupsRequestDict` | `amazon_elasticache/models/action_describe_user_groups_request.py` |
| `DescribeUserGroupsErrorBody` | `amazon_elasticache/errors/describe_user_groups_error.py` |

### client.user_group_api.modify_user_group

- **Route**: `POST /?Action=ModifyUserGroup`
- **Auth**: `sigv4`
- **Signature**: `def modify_user_group(body: ActionModifyUserGroupRequest | ActionModifyUserGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyUserGroupErrorBody]`
- **Error**: `ModifyUserGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyUserGroupRequest` | `amazon_elasticache/models/action_modify_user_group_request.py` |
| `ActionModifyUserGroupRequestDict` | `amazon_elasticache/models/action_modify_user_group_request.py` |
| `ModifyUserGroupErrorBody` | `amazon_elasticache/errors/modify_user_group_error.py` |

