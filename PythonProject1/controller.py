from flask import Blueprint, request, jsonify
from repository import UserRepository

# Define a Blueprint (modular way to group routes)
user_bp = Blueprint("user", __name__)

# ------------------- GET ALL USERS -------------------
@user_bp.route("/users", methods=["GET"])
def get_users():
    # Fetch all users from repo
    users = UserRepository.get_all()

    # Convert objects to JSON response
    return jsonify([
        {"id": u.id, "firstName": u.firstName, "lastName": u.lastName, "email": u.email}
        for u in users
    ])

# ------------------- GET USER BY ID -------------------
@user_bp.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    # Fetch user by ID
    user = UserRepository.get_by_id(user_id)
    if user:
        return jsonify({"id": user.id, "firstName": user.firstName, "lastName": user.lastName, "email": user.email})
    return jsonify({"error": "User not found"}), 404

# ------------------- CREATE NEW USER -------------------
@user_bp.route("/users", methods=["POST"])
def create_user():
    # Get JSON request data
    data = request.json

    # Create new user in DB
    user = UserRepository.create(data["firstName"], data["lastName"], data["email"])

    # Return created user as JSON with status 201
    return jsonify({"id": user.id, "firstName": user.firstName, "lastName": user.lastName, "email": user.email}), 201

# ------------------- DELETE USER -------------------
@user_bp.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    # Delete user by ID
    if UserRepository.delete(user_id):
        return jsonify({"message": "User deleted"})
    return jsonify({"error": "User not found"}), 404