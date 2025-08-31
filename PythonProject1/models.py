from flask_sqlalchemy import SQLAlchemy

# Create a SQLAlchemy instance (will be linked with Flask later)
db = SQLAlchemy()

# Define a User model that maps to a "users" table in PostgreSQL
class User(db.Model):
    __tablename__ = "users"  # Explicit table name

    # Primary key column (auto-incrementing integer)
    id = db.Column(db.Integer, primary_key=True)

    # First name column (cannot be NULL, max length 50)
    firstName = db.Column(db.String(50), nullable=False)

    # Last name column (cannot be NULL, max length 50)
    lastName = db.Column(db.String(50), nullable=False)

    # Email column (must be unique and not NULL, max length 100)
    email = db.Column(db.String(100), unique=True, nullable=False)
