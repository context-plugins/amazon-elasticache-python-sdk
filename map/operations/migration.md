<!-- Generated file — do not edit; regenerated with the SDK. -->

# Migration — operations

Accessor: `client.migration` · Source: `amazon_elasticache/apis/migration.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.migration.start_migration

- **Route**: `POST /?Action=StartMigration`
- **Auth**: `sigv4`
- **Signature**: `def start_migration(body: ActionStartMigrationRequest | ActionStartMigrationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartMigrationErrorBody]`
- **Error**: `StartMigrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionStartMigrationRequest` | `amazon_elasticache/models/action_start_migration_request.py` |
| `ActionStartMigrationRequestDict` | `amazon_elasticache/models/action_start_migration_request.py` |
| `StartMigrationErrorBody` | `amazon_elasticache/errors/start_migration_error.py` |

### client.migration.stop_migration

- **Route**: `POST /?Action=StopMigration`
- **Auth**: `sigv4`
- **Signature**: `def stop_migration(body: ActionStopMigrationRequest | ActionStopMigrationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopMigrationErrorBody]`
- **Error**: `StopMigrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionStopMigrationRequest` | `amazon_elasticache/models/action_stop_migration_request.py` |
| `ActionStopMigrationRequestDict` | `amazon_elasticache/models/action_stop_migration_request.py` |
| `StopMigrationErrorBody` | `amazon_elasticache/errors/stop_migration_error.py` |

### client.migration.test_migration

- **Route**: `POST /?Action=TestMigration`
- **Auth**: `sigv4`
- **Signature**: `def test_migration(body: ActionTestMigrationRequest | ActionTestMigrationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TestMigrationErrorBody]`
- **Error**: `TestMigrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionTestMigrationRequest` | `amazon_elasticache/models/action_test_migration_request.py` |
| `ActionTestMigrationRequestDict` | `amazon_elasticache/models/action_test_migration_request.py` |
| `TestMigrationErrorBody` | `amazon_elasticache/errors/test_migration_error.py` |

