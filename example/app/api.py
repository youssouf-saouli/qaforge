"""Tiny in-memory REST API (articles) used as the target of API and load tests.

Run: python -m app.api  ->  http://localhost:8000
Author: Youssouf SAOULI
"""
from flask import Flask, jsonify, request, abort


def create_app():
    app = Flask(__name__)
    store = {1: {"id": 1, "title": "Hello", "content": "First article"}}

    @app.get("/")
    def index():
        return jsonify(service="articles-api", endpoints=["/articles", "/articles/<id>"])

    @app.get("/articles")
    def list_articles():
        return jsonify(list(store.values()))

    @app.get("/articles/<int:aid>")
    def get_article(aid):
        if aid not in store:
            abort(404)
        return jsonify(store[aid])

    @app.post("/articles")
    def create_article():
        data = request.get_json(silent=True) or {}
        if not data.get("title"):
            return jsonify(error="title is required"), 400
        aid = max(store, default=0) + 1
        store[aid] = {"id": aid, "title": data["title"], "content": data.get("content", "")}
        return jsonify(store[aid]), 201

    @app.delete("/articles/<int:aid>")
    def delete_article(aid):
        if store.pop(aid, None) is None:
            abort(404)
        return "", 204

    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=8000)
