from flask_marshmallow import Marshmallow
from models import Author, Post

ma = Marshmallow()

class AuthorSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Author
        load_instance = True

class PostSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Post
        include_fk = True # Include author_id in the output
        load_instance = True
    
    # Nested serialization to show Author details inside a Post (Requirement: GET /posts/{id})
    author = ma.Nested(AuthorSchema, only=("name", "email"))

author_schema = AuthorSchema()
authors_schema = AuthorSchema(many=True)
post_schema = PostSchema()
posts_schema = PostSchema(many=True)