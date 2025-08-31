from models import db, User

# Repository class: all database operations live here
class UserRepository:

    @staticmethod
    def get_all():
        # Fetch all users from the database
        return User.query.all()

    @staticmethod
    def get_by_id(user_id):
        # Fetch a single user by ID
        return User.query.get(user_id)

    @staticmethod
    def create(firstName, lastName, email):
        # Create a new User object (not saved yet)
        new_user = User(firstName=firstName, lastName=lastName, email=email)

        # Add it to the current database session
        db.session.add(new_user)

        # Commit transaction → actually inserts the row in PostgreSQL
        db.session.commit()

        return new_user

    # @staticmethod is a decorator used to define a method inside a class that does not depend on the instance (self) or the class itself (cls)
    @staticmethod
    def delete(user_id):
        # Find user by ID
        user = User.query.get(user_id)
        if user:
            # Delete the user from the session
            db.session.delete(user)

            # Commit transaction → row deleted from PostgreSQL
            db.session.commit()
            return True
        return False