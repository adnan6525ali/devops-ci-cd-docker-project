from flask import Blueprint, jsonify

api = Blueprint("api", __name__)


@api.get("/")
def health_check():
    return jsonify(
        {
            "message": "Flask API is running",
            "status": "success",
        }
    )


@api.get("/add/<int(signed=True):a>/<int(signed=True):b>")
def add_numbers(a: int, b: int):
    return jsonify(
        {
            "a": a,
            "b": b,
            "sum": a + b,
            "status": "success",
        }
    )
