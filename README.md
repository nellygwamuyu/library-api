A RESTful Library Management API built with **FastAPI**, **SQLModel**, and **PostgreSQL**. This project demonstrates CRUD operations, database integration, model relationships, and search functionality.

## Features

- Create a new book
- Retrieve all books
- Retrieve a single book by ID
- Search books by author or title
- Update book information
- Filter books by availability
- Categorize books using relationships
- PostgreSQL database integration using SQLModel

---

## Tech Stack

- Python 3.12+
- FastAPI
- SQLModel
- PostgreSQL
- Docker
- Uvicorn
- Python Dotenv

---

## Project Structure

```
library-api/
│
├── database/
│   ├── __init__.py
│   └── session.py
│
├── models/
│   ├── __init__.py
│   ├── book.py
│   └── category.py
│
├── .env
├── docker-compose.yml
├── main.py
└── README.md
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/nellygwamuyu/library-api.git ##change this url
cd library-api
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the virtual environment

```bash
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install fastapi uvicorn sqlmodel psycopg2-binary python-dotenv
```

---

## Start PostgreSQL

```bash
docker compose up -d
```

Verify the container is running

```bash
docker ps
```

---

## Configure Environment Variables

Create a `.env` file.

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/library_db
```

---

## Run the API

```bash
uvicorn main:app --reload
```

The API will be available at

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

Redoc Documentation

```
http://127.0.0.1:8000/redoc
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | Welcome message |
| POST | /books | Create a new book |
| GET | /books | Retrieve all books |
| GET | /books/{id} | Retrieve a book by ID |
| PATCH | /books/{id} | Update a book |
| GET | /books/search | Search books |
| POST | /categories | Create a category |

---

## Example Book JSON

```json
{
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "isbn": "9780743273565",
  "published_year": 1925
}
```

---

## Search Examples

Search by author

```
GET /books/search?author=Fitzgerald
```

Search by title

```
GET /books/search?title=Gatsby
```

Search by both

```
GET /books/search?author=Fitzgerald&title=Gatsby
```

---

## Author

**Leon Maina**

Business Analyst | Product Designer | Software Developer

Email: leonwahungu@gmail.com

GitHub: https://github.com/<your-github-username>

---

## License

This project was created for educational purposes as part of the PostgreSQL & SQLModel Lab.
````

Replace:

* `<your-username>` with your GitHub username (e.g., `Leon-Maina`)
* `<your-github-username>` with your actual GitHub profile.

This README is professional, GitHub-friendly, and suitable for submission as part of your lab.