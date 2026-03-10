# FastAPI Messages API

Simple FastAPI project with a MongoDB-backed `messages` module, organized in layers:

- `controller` (HTTP routes)
- `service` (business rules)
- `repository` (database access)
- `model` (domain entity)
- `dto` (request/response schemas)

## Tech Stack

- Python 3.13+
- FastAPI
- Uvicorn
- MongoDB
- Motor (async MongoDB driver)

## Project Structure

```text
fast_api/
├── db/
│   └── mongo.py
├── modules/
│   └── messages/
│       ├── controller.py
│       ├── service.py
│       ├── repository.py
│       ├── model.py
│       └── dto.py
├── main.py
└── main.http
```

## Environment Variables

- `MONGODB_URI` (default: `mongodb://127.0.0.1:27017`)
- `MONGODB_DB` (default: `fastapi`)

Example:

```bash
export MONGODB_URI="mongodb://127.0.0.1:27017"
export MONGODB_DB="fastapi"
```

## Run Locally

1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
python -m pip install -U pip
python -m pip install -r requirement.txt
```

3. Start the API:

```bash
python -m uvicorn main:app --reload
```

Open:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

### Base

- `GET /` - hello message
- `GET /health` - pings MongoDB

### Messages

- `POST /messages/` - create message
- `GET /messages/` - list messages (`limit` query param, 1..500)
- `GET /messages/{message_id}` - get one by id
- `GET /messages/search/?text=...&created_at=...` - exact match search
- `PUT /messages/{message_id}` - update text
- `DELETE /messages/{message_id}` - delete message

## Request/Response Notes

- Create/update payload:

```json
{
  "text": "hello"
}
```

- Message response:

```json
{
  "id": "69b035ecbe3691fa06e42b9d",
  "text": "hello",
  "created_at": "2026-03-10T15:17:00.237000+00:00"
}
```

- `message_id` must be a valid Mongo `ObjectId`.
- `created_at` search uses exact datetime matching.
