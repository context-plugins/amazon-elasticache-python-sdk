<!-- Generated file — do not edit; regenerated with the SDK. -->

# SnapshotApi — operations

Accessor: `client.snapshot_api` · Source: `amazon_elasticache/apis/snapshot_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.snapshot_api.create_snapshot

- **Route**: `POST /?Action=CreateSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def create_snapshot(body: ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateSnapshotErrorBody]`
- **Error**: `CreateSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateSnapshotRequest` | `amazon_elasticache/models/action_create_snapshot_request.py` |
| `ActionCreateSnapshotRequestDict` | `amazon_elasticache/models/action_create_snapshot_request.py` |
| `CreateSnapshotErrorBody` | `amazon_elasticache/errors/create_snapshot_error.py` |

### client.snapshot_api.delete_snapshot

- **Route**: `POST /?Action=DeleteSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def delete_snapshot(body: ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSnapshotErrorBody]`
- **Error**: `DeleteSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteSnapshotRequest` | `amazon_elasticache/models/action_delete_snapshot_request.py` |
| `ActionDeleteSnapshotRequestDict` | `amazon_elasticache/models/action_delete_snapshot_request.py` |
| `DeleteSnapshotErrorBody` | `amazon_elasticache/errors/delete_snapshot_error.py` |

### client.snapshot_api.describe_snapshots

- **Route**: `POST /?Action=DescribeSnapshots`
- **Auth**: `sigv4`
- **Signature**: `def describe_snapshots(body: ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSnapshotsErrorBody]`
- **Error**: `DescribeSnapshotsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeSnapshotsRequest` | `amazon_elasticache/models/action_describe_snapshots_request.py` |
| `ActionDescribeSnapshotsRequestDict` | `amazon_elasticache/models/action_describe_snapshots_request.py` |
| `DescribeSnapshotsErrorBody` | `amazon_elasticache/errors/describe_snapshots_error.py` |

