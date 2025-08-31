from flask import Flask
from models import db
from controller import user_bp

# Create Flask application
app = Flask(__name__)

# Configure PostgreSQL database connection
app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://postgres:postgres@localhost:5432/postgres"

# Disable unnecessary modification tracking
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize SQLAlchemy with Flask app
db.init_app(app)

# Create database tables inside PostgreSQL (if they don’t exist already)
with app.app_context():
    db.create_all()

# Register user routes from controller
app.register_blueprint(user_bp)

# Start Flask app
if __name__ == "__main__":
    app.run(debug=True)