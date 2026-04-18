from http import HTTPStatus

from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException


def register_error_handlers(app: Flask) -> None:
    """Register API-friendly JSON error responses."""

    @app.errorhandler(HTTPException)
    def handle_http_exception(error: HTTPException):
        response = {
            "error": error.name,
            "message": error.description,
            "status": "error",
        }
        return jsonify(response), error.code

    @app.errorhandler(Exception)
    def handle_unexpected_exception(error: Exception):
        response = {
            "error": HTTPStatus.INTERNAL_SERVER_ERROR.phrase,
            "message": "An unexpected error occurred.",
            "status": "error",
        }
        return jsonify(response), HTTPStatus.INTERNAL_SERVER_ERROR
