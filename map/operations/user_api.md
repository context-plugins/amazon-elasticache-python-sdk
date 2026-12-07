<!-- Generated file — do not edit; regenerated with the SDK. -->

# UserApi — operations

Accessor: `client.user_api` · Source: `amazon_elasticache/apis/user_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.user_api.create_user

- **Route**: `POST /?Action=CreateUser`
- **Auth**: `sigv4`
- **Signature**: `def create_user(body: ActionCreateUserRequest | ActionCreateUserRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateUserErrorBody]`
- **Error**: `CreateUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateUserRequest` | `amazon_elasticache/models/action_create_user_request.py` |
| `ActionCreateUserRequestDict` | `amazon_elasticache/models/action_create_user_request.py` |
| `CreateUserErrorBody` | `amazon_elasticache/errors/create_user_error.py` |

### client.user_api.delete_user

- **Route**: `POST /?Action=DeleteUser`
- **Auth**: `sigv4`
- **Signature**: `def delete_user(body: ActionDeleteUserRequest | ActionDeleteUserRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserErrorBody]`
- **Error**: `DeleteUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteUserRequest` | `amazon_elasticache/models/action_delete_user_request.py` |
| `ActionDeleteUserRequestDict` | `amazon_elasticache/models/action_delete_user_request.py` |
| `DeleteUserErrorBody` | `amazon_elasticache/errors/delete_user_error.py` |

### client.user_api.describe_users

- **Route**: `POST /?Action=DescribeUsers`
- **Auth**: `sigv4`
- **Signature**: `def describe_users(body: ActionDescribeUsersRequest | ActionDescribeUsersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeUsersErrorBody]`
- **Error**: `DescribeUsersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeUsersRequest` | `amazon_elasticache/models/action_describe_users_request.py` |
| `ActionDescribeUsersRequestDict` | `amazon_elasticache/models/action_describe_users_request.py` |
| `DescribeUsersErrorBody` | `amazon_elasticache/errors/describe_users_error.py` |

### client.user_api.modify_user

- **Route**: `POST /?Action=ModifyUser`
- **Auth**: `sigv4`
- **Signature**: `def modify_user(body: ActionModifyUserRequest | ActionModifyUserRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyUserErrorBody]`
- **Error**: `ModifyUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyUserRequest` | `amazon_elasticache/models/action_modify_user_request.py` |
| `ActionModifyUserRequestDict` | `amazon_elasticache/models/action_modify_user_request.py` |
| `ModifyUserErrorBody` | `amazon_elasticache/errors/modify_user_error.py` |

