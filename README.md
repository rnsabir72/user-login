# Student Management System API

A beginner-friendly FastAPI project demonstrating Object-Oriented Programming (OOP) concepts in Python.

## Features

- **CRUD Operations**: Create, Read, Update, Delete student records
- **Data Validation**: Using Pydantic models
- **OOP Principles**: Classes, Inheritance, Encapsulation, Polymorphism
- **Authentication**: JWT-based login system
- **API Documentation**: Auto-generated with Swagger UI

## Project Structure

```
student_management/
├── main.py          # FastAPI application with endpoints
├── models.py        # Pydantic data models
├── services.py      # Business logic with OOP
├── index.html       # Web UI (open in browser)
├── requirements.txt # Python dependencies
└── README.md        # This file
```

## OOP Concepts Demonstrated

### 1. Classes and Objects
- `Student` class represents a student entity
- `StudentRepository` class handles data operations
- `StudentService` class contains business logic

### 2. Encapsulation
- Private attributes (e.g., `_students`, `_id_counter`)
- Public methods to access/modify data
- Controlled access through service methods

### 3. Inheritance
- `StudentBase` → `StudentCreate`, `StudentUpdate`, `StudentResponse`
- Reusable base attributes and validation

### 4. Polymorphism
- `to_dict()` method works differently for each model
- `__str__` and `__repr__` methods overridden

### 5. Abstraction
- Repository pattern abstracts data storage
- Service layer abstracts business logic

## Installation

1. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the API

Start the server:
```bash
uvicorn main:app --reload
```

The API will be available at:
- **Base URL**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Web UI

Open `index.html` in your browser:
- **UI URL**: file:///path/to/index.html (or serve it with a local server)

The web UI provides:
- 👥 View all students
- ➕ Add new students
- ✏️ Edit student information
- 🗑️ Delete students
- 🔐 Login functionality
- 📊 API status indicator

To serve the HTML file properly:
```bash
# Option 1: Open directly in browser
# Just double-click index.html

# Option 2: Use Python's built-in server
python -m http.server 8080
# Then open: http://localhost:8080
```

## API Endpoints

### Student Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/students/` | Get all students |
| GET | `/students/{id}` | Get student by ID |
| POST | `/students/` | Create new student |
| PUT | `/students/{id}` | Update student |
| DELETE | `/students/{id}` | Delete student (soft) |
| POST | `/students/{id}/activate` | Reactivate student |
| GET | `/students/grade/{level}` | Filter by grade |
| GET | `/students/active/` | Get active students |

### Auth Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/login/` | Authenticate user |
| GET | `/health/` | Health check |

### Utility Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API welcome |
| GET | `/students/{id}/info` | Student details |

## Example Usage

### Create a Student
```bash
curl -X POST "http://localhost:8000/students/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "age": 20,
    "grade_level": "junior",
    "password": "secure123"
  }'
```

### Get All Students
```bash
curl -X GET "http://localhost:8000/students/"
```

### Update a Student
```bash
curl -X PUT "http://localhost:8000/students/1" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Smith",
    "age": 21
  }'
```

### Login
```bash
curl -X POST "http://localhost:8000/login/" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "secure123"
  }'
```

## Models

### Student Fields
- **id**: Integer (auto-generated)
- **name**: String (2-100 characters)
- **email**: String (valid email format)
- **age**: Integer (16-100)
- **grade_level**: Enum (freshman, sophomore, junior, senior, graduate)
- **password**: String (minimum 6 characters)
- **created_at**: DateTime (auto-generated)
- **is_active**: Boolean (default: True)

## Learning Outcomes

After studying this project, you will understand:

1. **FastAPI Basics**: Creating APIs, routing, dependencies
2. **Pydantic**: Data validation, models, serialization
3. **OOP Principles**: Classes, inheritance, encapsulation
4. **API Design**: RESTful conventions, status codes
5. **Authentication**: JWT tokens, password handling
6. **Project Structure**: Clean architecture, separation of concerns

## Technologies Used

- **Python 3.8+**
- **FastAPI**: Web framework
- **Pydantic**: Data validation
- **UVicorn**: ASGI server
- **PyJWT**: JWT authentication
- **HTML/CSS/JavaScript**: Web UI

## License

This project is for educational purposes.

## Author

Created for beginner Python developers learning FastAPI and OOP.
