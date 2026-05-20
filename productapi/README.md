# Product REST API

A Django REST Framework API with JWT authentication for managing products.

---

## Tech Stack

- Python / Django
- Django REST Framework
- SimpleJWT (JSON Web Tokens)

---

## Authentication

All product endpoints are **protected** and require a valid JWT access token.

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

---

### Products

| Method | URL | Access | Description |
|--------|-----|--------|-------------|
| `GET` | `/productapi/` | Authenticated | Get all products |
| `GET` | `/productapi/<id>/` | Authenticated | Get a single product |
| `POST` | `/productapi/` | Admin only | Create a new product |
| `PUT` | `/productapi/<id>/` | Admin only | Full update a product |
| `PATCH` | `/productapi/<id>/` | Admin only | Partial update a product |
| `DELETE` | `/productapi/<id>/` | Admin only | Delete a product |

> **Admin access** requires the user to be in the `admin` group.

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
  "user": {
    "username": "john",
    "email": "john@example.com"
  },
  "tokens": {
    "refresh": "<refresh_token>",
    "access": "<access_token>"
  }
}
```

---

### Get All Products

**GET** `/productapi/`

```json
// Response
[
  {
    "id": 1,
    "name": "Product A",
    ...
  }
]
```

---

### Create Product (Admin)

**POST** `/productapi/`

```json
// Request
{
  "name": "New Product",
  ...
}

// Response
{
  "id": 3,
  "name": "New Product",
  ...
}
```

---

### Update Product (Admin)

**PUT** `/productapi/1/` — Full update (all fields required)

**PATCH** `/productapi/1/` — Partial update (only changed fields)

---

### Delete Product (Admin)

**DELETE** `/productapi/1/`

```json
// Response
{
  "message": "Product Deleted",
  "status": true
}
```

---

## Error Responses

| Status | Meaning |
|--------|---------|
| `403` | Forbidden — user is not in the `admin` group |
| `404` | Product not found |
| `401` | Unauthorized — missing or invalid JWT token |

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
