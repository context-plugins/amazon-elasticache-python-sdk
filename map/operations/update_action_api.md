<!-- Generated file — do not edit; regenerated with the SDK. -->

# UpdateActionApi — operations

Accessor: `client.update_action_api` · Source: `amazon_elasticache/apis/update_action_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.update_action_api.batch_apply_update_action

- **Route**: `POST /?Action=BatchApplyUpdateAction`
- **Auth**: `sigv4`
- **Signature**: `def batch_apply_update_action(body: ActionBatchApplyUpdateActionRequest | ActionBatchApplyUpdateActionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchApplyUpdateActionErrorBody]`
- **Error**: `BatchApplyUpdateActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionBatchApplyUpdateActionRequest` | `amazon_elasticache/models/action_batch_apply_update_action_request.py` |
| `ActionBatchApplyUpdateActionRequestDict` | `amazon_elasticache/models/action_batch_apply_update_action_request.py` |
| `BatchApplyUpdateActionErrorBody` | `amazon_elasticache/errors/batch_apply_update_action_error.py` |

### client.update_action_api.batch_stop_update_action

- **Route**: `POST /?Action=BatchStopUpdateAction`
- **Auth**: `sigv4`
- **Signature**: `def batch_stop_update_action(body: ActionBatchStopUpdateActionRequest | ActionBatchStopUpdateActionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchStopUpdateActionErrorBody]`
- **Error**: `BatchStopUpdateActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionBatchStopUpdateActionRequest` | `amazon_elasticache/models/action_batch_stop_update_action_request.py` |
| `ActionBatchStopUpdateActionRequestDict` | `amazon_elasticache/models/action_batch_stop_update_action_request.py` |
| `BatchStopUpdateActionErrorBody` | `amazon_elasticache/errors/batch_stop_update_action_error.py` |

### client.update_action_api.describe_update_actions

- **Route**: `POST /?Action=DescribeUpdateActions`
- **Auth**: `sigv4`
- **Signature**: `def describe_update_actions(body: ActionDescribeUpdateActionsRequest | ActionDescribeUpdateActionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeUpdateActionsErrorBody]`
- **Error**: `DescribeUpdateActionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeUpdateActionsRequest` | `amazon_elasticache/models/action_describe_update_actions_request.py` |
| `ActionDescribeUpdateActionsRequestDict` | `amazon_elasticache/models/action_describe_update_actions_request.py` |
| `DescribeUpdateActionsErrorBody` | `amazon_elasticache/errors/describe_update_actions_error.py` |

