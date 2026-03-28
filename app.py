import string
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

# Initialize Flask app and configurations
app = Flask(__name__)
CORS(app)


# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db = SQLAlchemy(app)

# initialize JWT
app.config["JWT_SECRET_KEY"] = "super-secret-key"
jwt = JWTManager(app)



# Function to validate password
def is_valid_password(pwd):
    if len(pwd) != 8:
        return False
    # check if it contains at least one letter or symbol
    has_letter_or_symbol = any(
        c.isalpha() or (c in string.punctuation) for c in pwd
    )
    return has_letter_or_symbol





# Define User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    role = db.Column(db.String(20), default="user")
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    def __init__(self, name, email, password):
        self.name = name
        self.email = email
        self.password = password


# define notes model
class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200))
    user_id = db.Column(db.Integer)





@app.route("/api/notes", methods=["POST"])
@jwt_required()
def create_note():
    user_id = int(get_jwt_identity())
    data = request.get_json()

    if not data or not data.get("content"):
        return {"error": "Content required"}, 400

    note = Note(content=data["content"], user_id=user_id)
    db.session.add(note)
    db.session.commit()

    return {"message": "Note created"}, 201


@app.route("/api/notes", methods=["GET"])
@jwt_required()
def get_notes():
    user_id = int(get_jwt_identity())
    claims = get_jwt()
    role = claims.get("role")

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

    note = Note.query.filter_by(id=id, user_id=user_id).first()
    claims = get_jwt()
    role = claims.get("role")

    if role != "admin" and note.user_id != user_id:
        return {"error": "Unauthorized"}, 403

        if not note:
            return {"error": "Note not found"}, 404

    db.session.delete(note)
    db.session.commit()

    return {"message": "Deleted"}


@app.route("/api/notes/<int:id>", methods=["PUT"])
@jwt_required()
def update_note(id):
    user_id = int(get_jwt_identity())
    data = request.get_json()

    note = Note.query.filter_by(id=id, user_id=user_id).first()
    claims = get_jwt()
    role = claims.get("role")

    if role != "admin" and note.user_id != user_id:
        return {"error": "Unauthorized"}, 403

        if not note:
            return {"error": "Note not found"}, 404

    note.content = data.get("content", note.content)

    db.session.commit()

    return {"message": "Updated"}


# Registration route
@app.route("/api/register", methods=["POST"])
def api_register():
    data = request.get_json()

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    if not name or not email or not password:
        return {"error": "All fields required"}, 400
    

    if User.query.filter_by(email=email).first():
        return {"error": "Email already exists"}, 400
    if not is_valid_password(password):
        return {"error": "Password must be 8 chars with letter/symbol"}, 400

    hashed_password = generate_password_hash(password)

    new_user = User(name=name, email=email, password=hashed_password)

    db.session.add(new_user)
    db.session.commit()

    return {"message": "User registered"}, 201





@app.route("/api/login", methods=["POST"])
def api_login():
    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return {"error": "Email and password required"}, 400

    found_user = User.query.filter_by(email=email).first()

    if not found_user:
        return {"error": "User not found"}, 404

    if not check_password_hash(found_user.password, password):
        return {"error": "Invalid password"}, 401

    #    Create JWT token
    token = create_access_token(
        identity=str(found_user.id),
        additional_claims={"role": found_user.role}
        )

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
        return {"error": "User not found"}, 404

    db.session.delete(user)
    db.session.commit()

    return {"message": "Account deleted"}, 200



# Run the app
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)