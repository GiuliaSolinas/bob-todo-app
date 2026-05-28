# Todo Application - Technical Plan

## Overview
A simple todo application with Flask backend and vanilla JavaScript frontend, using SQLite for data persistence. Single-user CRUD operations for managing todo items.

---

## 1. Project Directory Structure

```
todo-app/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── models.py              # Database models
│   ├── config.py              # Configuration settings
│   ├── requirements.txt       # Python dependencies
│   └── instance/
│       └── todos.db          # SQLite database (auto-generated)
├── frontend/
│   ├── index.html            # Main HTML page
│   ├── css/
│   │   └── styles.css        # Application styles
│   └── js/
│       ├── app.js            # Main application logic
│       └── api.js            # API communication layer
└── README.md                 # Project documentation
```

### Directory Explanation

**backend/**
- Contains all Flask server code
- `app.py`: Main entry point with route definitions
- `models.py`: SQLAlchemy ORM models for database
- `config.py`: Environment and database configuration
- `instance/`: Flask instance folder for SQLite database

**frontend/**
- Static files served by Flask or standalone
- `index.html`: Single-page application structure
- `css/`: Styling files
- `js/`: JavaScript modules for UI and API interaction

---

## 2. API Endpoints

### Base URL: `http://localhost:5000/api`

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|--------------|----------|
| GET | `/todos` | Get all todos | None | `[{id, title, description, completed, created_at}]` |
| GET | `/todos/<id>` | Get single todo | None | `{id, title, description, completed, created_at}` |
| POST | `/todos` | Create new todo | `{title, description?}` | `{id, title, description, completed, created_at}` |
| PUT | `/todos/<id>` | Update todo | `{title?, description?, completed?}` | `{id, title, description, completed, created_at}` |
| DELETE | `/todos/<id>` | Delete todo | None | `{message: "Todo deleted"}` |

### Request/Response Examples

**POST /api/todos**
```json
Request:
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}

Response (201 Created):
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-05-28T09:00:00Z"
}
```

**PUT /api/todos/1**
```json
Request:
{
  "completed": true
}

Response (200 OK):
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": true,
  "created_at": "2026-05-28T09:00:00Z"
}
```

### Error Responses

All endpoints return appropriate HTTP status codes:
- `200 OK`: Successful GET, PUT
- `201 Created`: Successful POST
- `204 No Content`: Successful DELETE
- `400 Bad Request`: Invalid input data
- `404 Not Found`: Todo not found
- `500 Internal Server Error`: Server error

---

## 3. Database Schema

### Table: `todos`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique identifier |
| title | VARCHAR(200) | NOT NULL | Todo title |
| description | TEXT | NULLABLE | Optional detailed description |
| completed | BOOLEAN | NOT NULL, DEFAULT FALSE | Completion status |
| created_at | DATETIME | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Creation timestamp |

### SQLAlchemy Model Definition

```python
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Todo(db.Model):
    __tablename__ = 'todos'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    completed = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'created_at': self.created_at.isoformat()
        }
```

---

## 4. Technology Stack

### Backend

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.9+ | Programming language |
| Flask | 3.0+ | Web framework |
| Flask-SQLAlchemy | 3.1+ | ORM for database operations |
| Flask-CORS | 4.0+ | Cross-origin resource sharing |
| SQLite | 3.x | Database (built-in with Python) |

**Python Dependencies** (`requirements.txt`):
```
Flask==3.0.0
Flask-SQLAlchemy==3.1.1
Flask-CORS==4.0.0
```

### Frontend

| Technology | Version | Purpose |
|------------|---------|---------|
| HTML5 | - | Structure |
| CSS3 | - | Styling |
| Vanilla JavaScript | ES6+ | Application logic |
| Fetch API | - | HTTP requests |

**No build tools or frameworks required** - Pure vanilla JavaScript for simplicity.

### Development Tools

- **Code Editor**: VS Code (current environment)
- **API Testing**: Browser DevTools, curl, or Postman
- **Version Control**: Git

---

## 5. Architecture Overview

```mermaid
graph TB
    subgraph Frontend
        A[index.html] --> B[app.js]
        A --> C[styles.css]
        B --> D[api.js]
    end
    
    subgraph Backend
        E[Flask App] --> F[Routes]
        F --> G[models.py]
        G --> H[SQLAlchemy ORM]
        H --> I[SQLite Database]
    end
    
    D -->|HTTP REST API| F
    
    style A fill:#e1f5ff
    style E fill:#fff4e1
    style I fill:#f0f0f0
```

### Component Interactions

1. **User Interface Layer** (`index.html` + `styles.css`)
   - Displays todo list
   - Provides forms for creating/editing todos
   - Handles user interactions

2. **Application Logic Layer** (`app.js`)
   - Manages UI state
   - Handles user events (clicks, form submissions)
   - Calls API layer for data operations
   - Updates DOM based on responses

3. **API Communication Layer** (`api.js`)
   - Encapsulates all HTTP requests
   - Uses Fetch API for REST calls
   - Handles request/response formatting
   - Error handling and status codes

4. **Backend API Layer** (`app.py` routes)
   - Receives HTTP requests
   - Validates input data
   - Calls database operations
   - Returns JSON responses

5. **Data Access Layer** (`models.py`)
   - SQLAlchemy ORM models
   - Database operations (CRUD)
   - Data validation and serialization

6. **Database Layer** (SQLite)
   - Persistent data storage
   - File-based database (`todos.db`)

---

## 6. Implementation Steps

### Phase 1: Backend Setup
1. Create project directory structure
2. Set up Python virtual environment
3. Install Flask and dependencies
4. Create database models
5. Implement API endpoints
6. Test API with curl or Postman

### Phase 2: Frontend Development
7. Create HTML structure
8. Implement CSS styling
9. Build API communication layer
10. Develop application logic
11. Connect frontend to backend

### Phase 3: Testing & Refinement
12. Test all CRUD operations
13. Handle edge cases and errors
14. Add loading states and user feedback
15. Polish UI/UX

---

## 7. Key Features

### Core Functionality
- ✅ Create new todos with title and optional description
- ✅ View all todos in a list
- ✅ Mark todos as complete/incomplete
- ✅ Edit existing todos
- ✅ Delete todos
- ✅ Persist data in SQLite database

### User Experience
- Clean, intuitive interface
- Real-time updates without page refresh
- Visual feedback for actions
- Error handling and validation
- Responsive design (mobile-friendly)

---

## 8. Configuration Details

### Flask Configuration (`config.py`)
```python
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///todos.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
```

### CORS Configuration
Enable CORS to allow frontend-backend communication during development:
```python
from flask_cors import CORS
CORS(app, resources={r"/api/*": {"origins": "*"}})
```

---

## 9. Running the Application

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Server runs on: `http://localhost:5000`

### Frontend
Option 1: Serve via Flask (recommended for simplicity)
- Flask serves static files automatically

Option 2: Use Python's built-in server
```bash
cd frontend
python -m http.server 8000
```
Frontend accessible at: `http://localhost:8000`

---

## 10. Future Enhancements (Optional)

If you want to expand later:
- Add user authentication
- Implement todo categories/tags
- Add due dates and reminders
- Enable todo prioritization
- Add search and filter functionality
- Implement data export (JSON/CSV)
- Add dark mode toggle
- Deploy to cloud platform (Heroku, PythonAnywhere)

---

## Summary

This plan provides a complete blueprint for building a simple, functional todo application. The architecture is straightforward, using proven technologies that work well together. The separation of concerns (frontend/backend) makes the code maintainable and allows for future expansion if needed.

**Estimated Development Time**: 4-6 hours for a complete, working application with basic styling.