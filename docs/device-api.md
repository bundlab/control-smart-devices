# Device Management API

The device API lets clients list, create, read, update, and delete smart
devices. The examples below assume that the backend is running locally at:

```text
http://127.0.0.1:8000
```

The current device endpoints do not require authentication.

## Interactive documentation

FastAPI also generates documentation from the running application:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
- OpenAPI schema: `http://127.0.0.1:8000/openapi.json`

## Endpoint summary

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/devices/` | List all devices |
| `POST` | `/devices/` | Create a device |
| `GET` | `/devices/{device_id}` | Get one device |
| `PUT` | `/devices/{device_id}` | Update selected fields on a device |
| `DELETE` | `/devices/{device_id}` | Delete a device |

The collection routes are declared with a trailing slash. Requests to
`/devices` are automatically redirected to `/devices/` with HTTP `307`.

## Device fields

| Field | Type | Create | Update | Description |
| --- | --- | --- | --- | --- |
| `id` | integer | Generated | No | Database identifier |
| `name` | string | Required | Optional | Human-readable device name |
| `type` | string | Required | Optional | One of the supported device types below |
| `room` | string | Required | Optional | Room containing the device |
| `topic` | string | Required | No | Unique MQTT topic; cannot be changed by the update endpoint |
| `status` | boolean | Defaults to `false` | Optional | Whether the device is on (`true`) or off (`false`) |
| `created_at` | datetime string | Generated | No | Creation time returned in ISO 8601 format |

Supported `type` values are:

- `Light`
- `Smart Plug`
- `Fan`
- `Thermostat`
- `Camera`
- `TV`
- `Sensor`

## List devices

```http
GET /devices/
```

### Parameters and request body

This endpoint has no path or query parameters and no request body.

### Example request

```bash
curl http://127.0.0.1:8000/devices/
```

### Successful response

`200 OK`

```json
[
  {
    "id": 1,
    "name": "Living Room Lamp",
    "type": "Light",
    "room": "Living Room",
    "topic": "home/living_room/lamp",
    "status": false,
    "created_at": "2026-12-13T20:15:30Z"
  }
]
```

When no devices exist, the response is an empty array:

```json
[]
```

## Create a device

```http
POST /devices/
```

### Parameters

This endpoint has no path or query parameters.

### Request body

All four fields are required:

```json
{
  "name": "Living Room Lamp",
  "type": "Light",
  "room": "Living Room",
  "topic": "home/living_room/lamp"
}
```

### Example request

```bash
curl --request POST http://127.0.0.1:8000/devices/ \
  --header "Content-Type: application/json" \
  --data '{
    "name": "Living Room Lamp",
    "type": "Light",
    "room": "Living Room",
    "topic": "home/living_room/lamp"
  }'
```

### Successful response

The current implementation returns `200 OK` after creating the device.

```json
{
  "id": 1,
  "name": "Living Room Lamp",
  "type": "Light",
  "room": "Living Room",
  "topic": "home/living_room/lamp",
  "status": false,
  "created_at": "2026-12-13T20:15:30Z"
}
```

### Common error response

`422 Unprocessable Entity` is returned when a required field is missing, a
field has the wrong type, or `type` is not one of the supported values.

```json
{
  "detail": [
    {
      "type": "enum",
      "loc": ["body", "type"],
      "msg": "Input should be 'Light', 'Smart Plug', 'Fan', 'Thermostat', 'Camera', 'TV' or 'Sensor'",
      "input": "UnknownDevice"
    }
  ]
}
```

## Get a device

```http
GET /devices/{device_id}
```

### Path parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `device_id` | integer | Yes | ID of the device to retrieve |

This endpoint has no query parameters and no request body.

### Example request

```bash
curl http://127.0.0.1:8000/devices/1
```

### Successful response

`200 OK`

```json
{
  "id": 1,
  "name": "Living Room Lamp",
  "type": "Light",
  "room": "Living Room",
  "topic": "home/living_room/lamp",
  "status": false,
  "created_at": "2026-12-13T20:15:30Z"
}
```

### Common error responses

`404 Not Found` is returned when the ID does not match a device.

```json
{
  "detail": "Device not found"
}
```

`422 Unprocessable Entity` is returned when `device_id` is not an integer.

## Update a device

```http
PUT /devices/{device_id}
```

Although this endpoint uses `PUT`, it updates only the fields supplied in the
request. Omitted fields keep their current values.

### Path parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `device_id` | integer | Yes | ID of the device to update |

### Request body

Every request-body field is optional:

| Field | Type | Description |
| --- | --- | --- |
| `name` | string | New device name |
| `type` | string | New supported device type; an explicit `null` is rejected |
| `room` | string | New room name |
| `status` | boolean | New on/off state |

The `topic` field is not part of the update schema and cannot be changed with
this endpoint.

```json
{
  "room": "Bedroom",
  "status": true
}
```

### Example request

```bash
curl --request PUT http://127.0.0.1:8000/devices/1 \
  --header "Content-Type: application/json" \
  --data '{
    "room": "Bedroom",
    "status": true
  }'
```

### Successful response

`200 OK`

```json
{
  "id": 1,
  "name": "Living Room Lamp",
  "type": "Light",
  "room": "Bedroom",
  "topic": "home/living_room/lamp",
  "status": true,
  "created_at": "2026-12-13T20:15:30Z"
}
```

### Common error responses

- `404 Not Found` with `{"detail": "Device not found"}` when the device does
  not exist.
- `422 Unprocessable Entity` when `device_id` is not an integer, a field has
  the wrong type, `type` is `null`, or `type` is unsupported.

## Delete a device

```http
DELETE /devices/{device_id}
```

### Path parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `device_id` | integer | Yes | ID of the device to delete |

This endpoint has no query parameters and no request body.

### Example request

```bash
curl --request DELETE http://127.0.0.1:8000/devices/1
```

### Successful response

`200 OK`

```json
{
  "message": "Device deleted"
}
```

### Common error responses

- `404 Not Found` with `{"detail": "Device not found"}` when the device does
  not exist.
- `422 Unprocessable Entity` when `device_id` is not an integer.

## Common HTTP status codes

| Status | Meaning in this API |
| --- | --- |
| `200 OK` | A device operation completed successfully |
| `307 Temporary Redirect` | `/devices` was requested without the canonical trailing slash |
| `404 Not Found` | The requested device ID does not exist |
| `422 Unprocessable Entity` | FastAPI could not validate a path parameter or JSON body |

