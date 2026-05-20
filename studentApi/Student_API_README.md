# Student REST API

A Django REST Framework API with JWT authentication for managing student records.

---

## Tech Stack

- Python / Django
- Django REST Framework
- SimpleJWT (JSON Web Tokens)

---

## Authentication

All student endpoints are **protected** and require a valid JWT access token.

Include the token in every request header:

```
Authorization: Bearer <access_token>
```

---

## Endpoints

### Auth

| Method | URL | Access | Description |
|--------|-----|--------|-------------|
| `POST` | `/auth/register/` | Public | Register a new user |
| `GET` | `/auth/logout/` | Authenticated | Logout current user |

> New users are automatically added to the `studentsview` group on registration.

---

### Students

| Method | URL | Access | Description |
|--------|-----|--------|-------------|
| `GET` | `/studentapi/` | `studentsview` permission | Get all students |
| `GET` | `/studentapi/?id=<roll_no>` | `studentsview` permission | Get a single student |
| `POST` | `/studentapi/` | Admin only | Create a new student |
| `PUT` | `/studentapi/` | Admin only | Full update a student (by `roll_no` in body) |
| `PATCH` | `/studentapi/?id=<roll_no>` | Admin only | Partial update a student |
| `DELETE` | `/studentapi/?id=<roll_no>` | Admin only | Delete a student |

> **Admin access** requires the user to be in the `admin` group.  
> **Read access** requires the `student.view_students` permission.

---

## Request & Response Examples

### Register

**POST** `/auth/register/`

```json
// Request
{
  "username": "john",
  "email": "john@example.com",
  "password": "secret123"
}

// Response
{
  "tokens": {
    "refresh": "<refresh_token>",
    "access": "<access_token>"
  },
  "user": {
    "user_name": "john",
    "email": "john@example.com"
  }
}
```

---

### Get All Students

**GET** `/studentapi/`

```json
// Response
[
  {
    "roll_no": 1,
    "name": "Alice",
    ...
  }
]
```

---

### Get Single Student

**GET** `/studentapi/?id=1`

```json
// Response
{
  "roll_no": 1,
  "name": "Alice",
  ...
}
```

---

### Create Student (Admin)

**POST** `/studentapi/`

```json
// Request
{
  "roll_no": 5,
  "name": "Bob",
  ...
}

// Response
{
  "roll_no": 5,
  "name": "Bob",
  ...
}
```

---

### Full Update (Admin)

**PUT** `/studentapi/`

> `roll_no` must be included in the request body to identify the student.

```json
// Request
{
  "roll_no": 5,
  "name": "Bob Updated",
  ...
}

// Response
{
  "roll_no": 5,
  "name": "Bob Updated",
  ...
}
```

---

### Partial Update (Admin)

**PATCH** `/studentapi/?id=5`

```json
// Request
{
  "name": "Bob Patched"
}

// Response
{
  "id": 5,
  "message": "Updated"
}
```

---

### Delete Student (Admin)

**DELETE** `/studentapi/?id=5`

```json
// Response
{
  "message": "student with id 5 has been deleted"
}
```

---

## Error Responses

| Status | Meaning |
|--------|---------|
| `403` | Forbidden — insufficient group or permission |
| `404` | Student not found |
| `401` | Unauthorized — missing or invalid JWT token |

---

## Permissions Summary

| Action | Requirement |
|--------|-------------|
| Register | None (public) |
| Read students | `student.view_students` permission |
| Create / Update / Delete | Member of `admin` group |

---

## Getting Started

```bash
# Clone the repo
git clone https://github.com/your-username/your-repo.git
cd your-repo

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Create required groups
python manage.py shell -c "
from django.contrib.auth.models import Group
Group.objects.get_or_create(name='admin')
Group.objects.get_or_create(name='studentsview')
"

# Run the server
python manage.py runserver
```

---

## Getting a JWT Token

Use the SimpleJWT token endpoint to obtain tokens:

```
POST /api/token/          → get access + refresh token
POST /api/token/refresh/  → refresh your access token
```
