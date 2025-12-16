from flask import Flask, request, jsonify
from models import db, Author, Post
from schemas import ma, author_schema, authors_schema, post_schema, posts_schema
from sqlalchemy.orm import joinedload
import os

app = Flask(__name__)

# Config: Using SQLite for simplicity, but easily switchable to PostgreSQL
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'db.sqlite')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
ma.init_app(app)

# Create tables on first run
with app.app_context():
    db.create_all()

# --- AUTHOR ENDPOINTS ---

@app.route('/authors', methods=['POST'])
def add_author():
    name = request.json['name']
    email = request.json['email']
    
    # Check if email exists
    if Author.query.filter_by(email=email).first():
        return jsonify({"message": "Email already exists"}), 400

    new_author = Author(name=name, email=email)
    db.session.add(new_author)
    db.session.commit()
    return author_schema.jsonify(new_author), 201

@app.route('/authors', methods=['GET'])
def get_authors():
    all_authors = Author.query.all()
    return authors_schema.jsonify(all_authors)

@app.route('/authors/<id>', methods=['GET'])
def get_author(id):
    author = Author.query.get_or_404(id)
    return author_schema.jsonify(author)

@app.route('/authors/<id>', methods=['PUT'])
def update_author(id):
    author = Author.query.get_or_404(id)
    name = request.json.get('name')
    email = request.json.get('email')

    if name: author.name = name
    if email: author.email = email
    
    db.session.commit()
    return author_schema.jsonify(author)

@app.route('/authors/<id>', methods=['DELETE'])
def delete_author(id):
    author = Author.query.get_or_404(id)
    # The database will automatically delete associated posts due to cascade options
    db.session.delete(author)
    db.session.commit()
    return jsonify({"message": "Author and associated posts deleted"})

# --- POST ENDPOINTS ---

@app.route('/posts', methods=['POST'])
def add_post():
    title = request.json['title']
    content = request.json['content']
    author_id = request.json['author_id']
    
    # Requirement: Validate Author Existence
    if not Author.query.get(author_id):
        return jsonify({"error": "Author ID does not exist"}), 400

    new_post = Post(title=title, content=content, author_id=author_id)
    db.session.add(new_post)
    db.session.commit()
    return post_schema.jsonify(new_post), 201

@app.route('/posts', methods=['GET'])
def get_posts():
    # Filtering by author_id
    author_id = request.args.get('author_id')
    
    if author_id:
        posts = Post.query.filter_by(author_id=author_id).all()
    else:
        # Requirement: Avoid N+1 Problem
        # using joinedload to fetch author data in the same query
        posts = Post.query.options(joinedload(Post.author)).all()
        
    return posts_schema.jsonify(posts)

@app.route('/posts/<id>', methods=['GET'])
def get_post(id):
    # Requirement: Include Author details
    post = Post.query.options(joinedload(Post.author)).get_or_404(id)
    return post_schema.jsonify(post)

@app.route('/posts/<id>', methods=['PUT'])
def update_post(id):
    post = Post.query.get_or_404(id)
    title = request.json.get('title')
    content = request.json.get('content')

    if title: post.title = title
    if content: post.content = content

    db.session.commit()
    return post_schema.jsonify(post)

@app.route('/posts/<id>', methods=['DELETE'])
def delete_post(id):
    post = Post.query.get_or_404(id)
    db.session.delete(post)
    db.session.commit()
    return jsonify({"message": "Post deleted"})

# --- NESTED RESOURCE ENDPOINT ---

@app.route('/authors/<id>/posts', methods=['GET'])
def get_author_posts(id):
    # Retrieve all posts for a specific author
    # First check if author exists
    Author.query.get_or_404(id)
    posts = Post.query.filter_by(author_id=id).all()
    return posts_schema.jsonify(posts)

if __name__ == '__main__':
    app.run(debug=True)