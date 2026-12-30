# CII & UBL by InvoiceXML API reference

All CII & UBL by InvoiceXML calls go through Deskline unified dispatch:

```
POST /v1/platform/dispatch
{ "serviceId": "cii-ubl-by-invoicexml", "category": "accounting",
  "resource": "<resource>", "operation": "<operation>",
  "consumerId": "<end user id>", "record": { }, "id": "<record id>",
  "limit": 25, "cursor": "<cursor>", "scopes": ["<resource>:read"] }
```

List responses carry `data` plus a `pagination` block with
`nextCursor` and `hasMore`. Errors use the shared Deskline
envelope: `code`, `message`, `fix`, `guideUrl`, and `details`
with a `requestId`.

## Resources

### invoices

Operations: list, get, create, update, void, delete and batch.
Custom fields: lossless.

| Operation | Client method |
| --- | --- |
| list | `list_invoices(limit=, cursor=), list_all_invoices(), iterate_invoices()` |
| get | `get_invoices(record_id)` |
| create | `create_invoices(record)` |
| update | `update_invoices(record_id, record)` |
| void | `void_invoices(record_id)` |
| delete | `delete_invoices(record_id)` |
| batch | `batch_invoices(records, item_operation=)` |

### validation

Operations: list, get, create, update, void, delete and batch.
Custom fields: lossless.

| Operation | Client method |
| --- | --- |
| list | `list_validation(limit=, cursor=), list_all_validation(), iterate_validation()` |
| get | `get_validation(record_id)` |
| create | `create_validation(record)` |
| update | `update_validation(record_id, record)` |
| void | `void_validation(record_id)` |
| delete | `delete_validation(record_id)` |
| batch | `batch_validation(records, item_operation=)` |

### conversion

Operations: list, get, create, update, void, delete and batch.
Custom fields: lossless.

| Operation | Client method |
| --- | --- |
| list | `list_conversion(limit=, cursor=), list_all_conversion(), iterate_conversion()` |
| get | `get_conversion(record_id)` |
| create | `create_conversion(record)` |
| update | `update_conversion(record_id, record)` |
| void | `void_conversion(record_id)` |
| delete | `delete_conversion(record_id)` |
| batch | `batch_conversion(records, item_operation=)` |

### extraction

Operations: list, get, create, update, void, delete and batch.
Custom fields: lossless.

| Operation | Client method |
| --- | --- |
| list | `list_extraction(limit=, cursor=), list_all_extraction(), iterate_extraction()` |
| get | `get_extraction(record_id)` |
| create | `create_extraction(record)` |
| update | `update_extraction(record_id, record)` |
| void | `void_extraction(record_id)` |
| delete | `delete_extraction(record_id)` |
| batch | `batch_extraction(records, item_operation=)` |

## Platform endpoints this client also uses

| Endpoint | Purpose |
| --- | --- |
| POST /v1/platform/dispatch | Every resource operation above |
| GET /v1/platform/coverage | Live coverage list for all connectors |
| GET /v1/end-users, POST /v1/end-users | End users for hosted connect |
| POST /v1/auth-sessions | Hosted connect sessions |
| GET /v1/webhook-endpoints, POST /v1/webhook-endpoints | Webhook endpoints |
| GET /health | Service health |
