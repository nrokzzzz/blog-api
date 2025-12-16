# Flask Blog API

A RESTful API for a simple blogging platform that manages Authors and Posts. This project demonstrates robust database modeling using **SQLAlchemy**, specifically focusing on **One-to-Many relationships**, **Foreign Key constraints**, and **Cascade Deletes**.

## 🛠 Tech Stack
- **Language:** Python 3.x
- **Framework:** Flask
- **ORM:** SQLAlchemy (Flask-SQLAlchemy)
- **Serialization:** Marshmallow (Flask-Marshmallow)
- **Database:** SQLite

## 🚀 Setup & Installation

1. **Install Dependencies:**
   ```bash
   pip install Flask Flask-SQLAlchemy Flask-Marshmallow marshmallow-sqlalchemy
Run the Application:

Bash

python app.py
The API will start at http://127.0.0.1:5000.

🗄 Database Schema
The database uses a One-to-Many relationship where one Author can have multiple Posts.

Authors Table: id (PK), name, email (Unique)

Posts Table: id (PK), title, content, author_id (FK)

Constraint: Deleting an author automatically deletes all their posts (Cascade Delete).

📖 API Documentation
👤 Authors
GET /authors - List all authors

GET /authors/<id> - Get single author

POST /authors - Create author ({"name": "...", "email": "..."})

PUT /authors/<id> - Update author

DELETE /authors/<id> - Delete author and their posts

📝 Posts
GET /posts - List all posts (with nested Author data)

GET /posts?author_id=1 - Filter posts by author

GET /posts/<id> - Get single post

POST /posts - Create post ({"title": "...", "content": "...", "author_id": 1})

PUT /posts/<id> - Update post

DELETE /posts/<id> - Delete post

🔗 Nested
GET /authors/<id>/posts - Get all posts for one author