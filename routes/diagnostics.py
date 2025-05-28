from flask import Blueprint, jsonify
from config import db

diagnostics_bp = Blueprint("diagnostics", __name__)

@diagnostics_bp.route("/api/collections", methods=["GET"])
def list_collections():
    collections = db.list_collection_names()
    return jsonify({"collections": collections})

@diagnostics_bp.route("/api/collections/<collection_name>", methods=["GET"])
def get_sample_document(collection_name):
    if collection_name not in db.list_collection_names():
        return jsonify({"error": f"Collection '{collection_name}' does not exist"}), 404

    doc = db[collection_name].find_one()
    if doc:
        doc["_id"] = str(doc["_id"])
        return jsonify(doc)
    return jsonify({"message": "No documents found"}), 404

@diagnostics_bp.route("/api/collections/<collection_name>/all", methods=["GET"])
def get_all_documents(collection_name):
    if collection_name not in db.list_collection_names():
        return jsonify({"error": f"Collection '{collection_name}' does not exist"}), 404

    documents = []
    for doc in db[collection_name].find():
        doc["_id"] = str(doc["_id"])
        documents.append(doc)

    return jsonify(documents)
