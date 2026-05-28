# Todo App Backend - Setup Guide

Flask REST API backend for the Todo application with SQLite database.

## Project Structure

```
backend/
├── app.py              # Main Flask application with API routes
├── models.py           # SQLAlchemy Todo model
├── database.py         # Database initialization
├── requirements.txt    # Python dependencies
└── todos.db           # SQLite database (auto-generated)
```

## Setup Instructions

### 1. Create Virtual Environment

```bash
cd backend
python3 -m venv venv
```

### 2. Activate Virtual Environment

**macOS/Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

The server will start at `http://localhost:5000`

## API Endpoints

### Base URL: `http://localhost:5000/api`

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| GET | `/todos` | Get all todos |
| GET | `/todos/<id>` | Get single todo |
| POST | `/todos` | Create new todo |
| PUT | `/todos/<id>` | Update todo |
| DELETE | `/todos/<id>` | Delete todo |

## Testing the API

### Health Check
```bash
curl http://localhost:5000/api/health
```

### Create a Todo
```bash
curl -X POST http://localhost:5000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, eggs, bread"}'
```

### Get All Todos
```bash
curl http://localhost:5000/api/todos
```

### Get Single Todo
```bash
curl http://localhost:5000/api/todos/1
```

### Update Todo
```bash
curl -X PUT http://localhost:5000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

### Delete Todo
```bash
curl -X DELETE http://localhost:5000/api/todos/1
```

## Database

- **Type**: SQLite
- **File**: `todos.db` (auto-generated on first run)
- **Location**: `backend/` directory

### Schema

**Table: todos**
- `id` - INTEGER PRIMARY KEY
- `title` - VARCHAR(200) NOT NULL
- `description` - TEXT
- `completed` - BOOLEAN DEFAULT FALSE
- `created_at` - DATETIME DEFAULT CURRENT_TIMESTAMP

## Features

✅ RESTful API design
✅ CORS enabled for frontend integration
✅ Input validation
✅ Error handling
✅ SQLite database with SQLAlchemy ORM
✅ Automatic database initialization
✅ JSON responses
✅ Proper HTTP status codes

## Development Notes

- The app runs in debug mode by default (change in production)
- CORS is configured to allow all origins (restrict in production)
- Database is created automatically on first run
- All timestamps are in UTC with ISO 8601 format

## Troubleshooting

**Import errors (flask_sqlalchemy, etc.):**
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt`

**Database errors:**
- Delete `todos.db` and restart the app to recreate the database

**Port already in use:**
- Change the port in `app.py`: `app.run(port=5001)`