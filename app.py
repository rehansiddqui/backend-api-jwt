import string
import logging
from logging.handlers import RotatingFileHandler
import os

from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash


# log files setup
if not os.path.exists("logs"):
    os.mkdir("logs")

logger = logging.getLogger("app_logger")
logger.setLevel(logging.INFO)

file_handler = RotatingFileHandler(
    "logs/app.log", maxBytes=1000000, backupCount=3
)

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

file_handler.setFormatter(formatter)
logger.addHandler(file_handler)


# APP SETUP  #
app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config["JWT_SECRET_KEY"] = "super-secret-key"

db = SQLAlchemy(app)
jwt = JWTManager(app)


# password validation
def is_valid_password(pwd):
    if len(pwd) != 8:
        return False
    return any(c.isalpha() or (c in string.punctuation) for c in pwd)


# user db
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    role = db.Column(db.String(20), default="user")
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)


class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200))
    user_id = db.Column(db.Integer)


#notes

@app.route("/api/notes", methods=["POST"])
@jwt_required()
def create_note():
    user_id = int(get_jwt_identity())
    data = request.get_json()

    logger.info(f"User {user_id} attempting to create note")

    if not data or not data.get("content"):
        logger.warning("Note creation failed - no content")
        return {"error": "Content required"}, 400

    note = Note(content=data["content"], user_id=user_id)
    db.session.add(note)
    db.session.commit()

    logger.info(f"Note created by user {user_id}")

    return {"message": "Note created"}, 201


@app.route("/api/notes", methods=["GET"])
@jwt_required()
def get_notes():
    user_id = int(get_jwt_identity())
    role = get_jwt().get("role")

    logger.info(f"User {user_id} fetching notes (role={role})")

    if role == "admin":
        notes = Note.query.all()
    else:
        notes = Note.query.filter_by(user_id=user_id).all()

    return {
        "notes": [{"id": n.id, "content": n.content} for n in notes]
    }


@app.route("/api/notes/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_note(id):
    user_id = int(get_jwt_identity())
    role = get_jwt().get("role")

    note = Note.query.filter_by(id=id).first()

    if not note:
        logger.warning(f"Delete failed - note {id} not found")
        return {"error": "Note not found"}, 404

    if role != "admin" and note.user_id != user_id:
        logger.error(f"Unauthorized delete attempt by user {user_id}")
        return {"error": "Unauthorized"}, 403

    db.session.delete(note)
    db.session.commit()

    logger.info(f"Note {id} deleted by user {user_id}")

    return {"message": "Deleted"}


@app.route("/api/notes/<int:id>", methods=["PUT"])
@jwt_required()
def update_note(id):
    user_id = int(get_jwt_identity())
    role = get_jwt().get("role")
    data = request.get_json()

    note = Note.query.filter_by(id=id).first()

    if not note:
        logger.warning(f"Update failed - note {id} not found")
        return {"error": "Note not found"}, 404

    if role != "admin" and note.user_id != user_id:
        logger.error(f"Unauthorized update attempt by user {user_id}")
        return {"error": "Unauthorized"}, 403

    note.content = data.get("content", note.content)
    db.session.commit()

    logger.info(f"Note {id} updated by user {user_id}")

    return {"message": "Updated"}


# auth

@app.route("/api/register", methods=["POST"])
def api_register():
    data = request.get_json()

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    logger.info(f"Registration attempt for email: {email}")

    if not name or not email or not password:
        logger.warning("Registration failed - missing fields")
        return {"error": "All fields required"}, 400

    if User.query.filter_by(email=email).first():
        logger.warning(f"Registration failed - email exists: {email}")
        return {"error": "Email already exists"}, 400

    if not is_valid_password(password):
        logger.warning("Registration failed - weak password")
        return {"error": "Password must be 8 chars with letter/symbol"}, 400

    hashed_password = generate_password_hash(password)

    new_user = User(name=name, email=email, password=hashed_password)
    db.session.add(new_user)
    db.session.commit()

    logger.info(f"User registered successfully: {email}")

    return {"message": "User registered"}, 201


@app.route("/api/login", methods=["POST"])
def api_login():
    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    logger.info(f"Login attempt for email: {email}")

    if not email or not password:
        logger.warning("Login failed - missing credentials")
        return {"error": "Email and password required"}, 400

    found_user = User.query.filter_by(email=email).first()

    if not found_user:
        logger.warning(f"Login failed - user not found: {email}")
        return {"error": "User not found"}, 404

    if not check_password_hash(found_user.password, password):
        logger.error(f"Login failed - wrong password: {email}")
        return {"error": "Invalid password"}, 401

    token = create_access_token(
        identity=str(found_user.id),
        additional_claims={"role": found_user.role}
    )

    logger.info(f"User {found_user.id} logged in successfully")

    return {
        "message": "Login successful",
        "token": token
    }, 200


@app.route("/api/delete-account", methods=["DELETE"])
@jwt_required()
def delete_account():
    user_id = get_jwt_identity()

    user = User.query.filter_by(id=user_id).first()

    if not user:
        logger.warning(f"Delete account failed - user {user_id} not found")
        return {"error": "User not found"}, 404

    db.session.delete(user)
    db.session.commit()

    logger.info(f"User {user_id} deleted account")

    return {"message": "Account deleted"}, 200



# run
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)