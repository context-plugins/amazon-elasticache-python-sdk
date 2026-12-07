<!-- Generated file — do not edit; regenerated with the SDK. -->

# ServerlessCacheSnapshotApi — operations

Accessor: `client.serverless_cache_snapshot_api` · Source: `amazon_elasticache/apis/serverless_cache_snapshot_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.serverless_cache_snapshot_api.create_serverless_cache_snapshot

- **Route**: `POST /?Action=CreateServerlessCacheSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def create_serverless_cache_snapshot(body: ActionCreateServerlessCacheSnapshotRequest | ActionCreateServerlessCacheSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateServerlessCacheSnapshotErrorBody]`
- **Error**: `CreateServerlessCacheSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateServerlessCacheSnapshotRequest` | `amazon_elasticache/models/action_create_serverless_cache_snapshot_request.py` |
| `ActionCreateServerlessCacheSnapshotRequestDict` | `amazon_elasticache/models/action_create_serverless_cache_snapshot_request.py` |
| `CreateServerlessCacheSnapshotErrorBody` | `amazon_elasticache/errors/create_serverless_cache_snapshot_error.py` |

### client.serverless_cache_snapshot_api.delete_serverless_cache_snapshot

- **Route**: `POST /?Action=DeleteServerlessCacheSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def delete_serverless_cache_snapshot(body: ActionDeleteServerlessCacheSnapshotRequest | ActionDeleteServerlessCacheSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteServerlessCacheSnapshotErrorBody]`
- **Error**: `DeleteServerlessCacheSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteServerlessCacheSnapshotRequest` | `amazon_elasticache/models/action_delete_serverless_cache_snapshot_request.py` |
| `ActionDeleteServerlessCacheSnapshotRequestDict` | `amazon_elasticache/models/action_delete_serverless_cache_snapshot_request.py` |
| `DeleteServerlessCacheSnapshotErrorBody` | `amazon_elasticache/errors/delete_serverless_cache_snapshot_error.py` |

### client.serverless_cache_snapshot_api.describe_serverless_cache_snapshots

- **Route**: `POST /?Action=DescribeServerlessCacheSnapshots`
- **Auth**: `sigv4`
- **Signature**: `def describe_serverless_cache_snapshots(body: ActionDescribeServerlessCacheSnapshotsRequest | ActionDescribeServerlessCacheSnapshotsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeServerlessCacheSnapshotsErrorBody]`
- **Error**: `DescribeServerlessCacheSnapshotsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeServerlessCacheSnapshotsRequest` | `amazon_elasticache/models/action_describe_serverless_cache_snapshots_request.py` |
| `ActionDescribeServerlessCacheSnapshotsRequestDict` | `amazon_elasticache/models/action_describe_serverless_cache_snapshots_request.py` |
| `DescribeServerlessCacheSnapshotsErrorBody` | `amazon_elasticache/errors/describe_serverless_cache_snapshots_error.py` |

### client.serverless_cache_snapshot_api.export_serverless_cache_snapshot

- **Route**: `POST /?Action=ExportServerlessCacheSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def export_serverless_cache_snapshot(body: ActionExportServerlessCacheSnapshotRequest | ActionExportServerlessCacheSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportServerlessCacheSnapshotErrorBody]`
- **Error**: `ExportServerlessCacheSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionExportServerlessCacheSnapshotRequest` | `amazon_elasticache/models/action_export_serverless_cache_snapshot_request.py` |
| `ActionExportServerlessCacheSnapshotRequestDict` | `amazon_elasticache/models/action_export_serverless_cache_snapshot_request.py` |
| `ExportServerlessCacheSnapshotErrorBody` | `amazon_elasticache/errors/export_serverless_cache_snapshot_error.py` |

