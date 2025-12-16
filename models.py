from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Author(db.Model):
    __tablename__ = 'authors'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    
    # Relationship: One Author has many Posts
    # 'cascade="all, delete"' ensures that when an Author is deleted, 
    # their posts are also deleted (Requirement: Data Integrity)
    posts = db.relationship('Post', backref='author', cascade="all, delete", lazy=True)

class Post(db.Model):
    __tablename__ = 'posts'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    
    # Foreign Key (Requirement: Data Models)
    author_id = db.Column(db.Integer, db.ForeignKey('authors.id'), nullable=False)