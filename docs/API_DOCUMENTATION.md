# HTTP interface

Summit exposes browser routes and one JSON report endpoint. Use same-origin session cookies. Forms submit URL-encoded fields with the hidden `token` from the current session. Start with a GET and retain cookies. A JSON body does not populate these form fields.

| Method and path | Handler | Normal result | Other behavior |
|---|---|---|---|
| GET, POST `/` | `account` | Sign-in HTML or 302 to `/welcome` | Invalid credentials render HTML 200 |
| GET, POST `/register` | `account` | Form or 302 to `/` with flash | Validation errors render HTML 200 |
| GET `/welcome` | `welcome` | Personalized HTML | Missing or stale user redirects to `/` |
| GET `/dashboard` | `welcome` under endpoint `dashboard` | Report HTML | Same redirect |
| GET `/report-data` | `report_data` | JSON 200 | Missing or stale identity 401, unknown filter 400 |
| GET `/charts.js` | `charts` | Public JavaScript library | No report rows |
| POST `/logout` | `logout` | Clears session, 302 to `/` | Missing or wrong token 400 |
| GET `/static/<path>` | Flask static handler | Asset | Missing asset 404 |

Both account paths redirect an authenticated session to `/welcome`. The POST hook runs first. Sign-in takes `email`, `password` and `token`. Registration also requires `username` and `confirm`. Responses receive `Cache-Control: no-store`. Framework error pages may be HTML.

## Report example

While signed in, open `/report-data?year=2017&region=South&category=Furniture`. A subset of the expected JSON is

```json
{"orders":89,"customers":82,"quantity":377}
```

Omit a filter or pass an empty value to include all. Case matters. Encode spaces as in `category=Office%20Supplies`. Only the first value per recognized key is read. Other keys are ignored.

- Numeric fields include `sales`, `profit`, `margin`, `aov`, `days`, `discount` and the three integers above.
- `months` contains 12 sales totals. `categories`, `regions`, `segments`, `shipping`, `products`, `sub` and `subprofit` contain label/number pairs.

See [measure definitions](DATA_ANALYSIS.md) and [authentication](AUTHENTICATION.md).

[Documentation index](INDEX.md)
