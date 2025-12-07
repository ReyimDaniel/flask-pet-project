from flask import Blueprint, request, jsonify
from flasgger import swag_from
from app.core.db import get_db
from app.repository import user_crud as crud
from app.schemas import user_schema as schemas

bp = Blueprint("users", __name__, url_prefix="/users")


@bp.route("/", methods=["GET"])
@swag_from({
    "responses": {
        200: {
            "description": "List users"
        }
    }
})
def list_users():
    db = next(get_db())
    users = crud.get_users(db)
    return jsonify([schemas.UserOut.model_validate(u).dict() for u in users])


@bp.route("/", methods=["POST"])
def create():
    db = next(get_db())
    data = schemas.UserCreate(**request.json)
    user = crud.create_user(db, data)
    return schemas.UserOut.model_validate(user).dict(), 201


@bp.route("/<int:user_id>", methods=["GET"])
def get_user(user_id):
    db = next(get_db())
    user = crud.get_user(db, user_id)
    if not user:
        return {"error": "Not found"}, 404
    return schemas.UserOut.model_validate(user).dict()


@bp.route("/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    db = next(get_db())
    data = schemas.UserUpdate(**request.json)
    user = crud.update_user(db, user_id, data)
    if not user:
        return {"error": "Not found"}, 404
    return schemas.UserOut.model_validate(user).dict()


@bp.route("/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    db = next(get_db())
    ok = crud.delete_user(db, user_id)
    return {"deleted": ok}
