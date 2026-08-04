from api import app, db
from api import models
from ariadne import load_schema_from_path, make_executable_schema, \
    graphql_sync, ObjectType
from ariadne.explorer.playground import PLAYGROUND_HTML
from flask import request, jsonify
from pathlib import Path

type_defs = load_schema_from_path(
    Path(__file__).resolve().parent / "schema.graphql"
)
schema = make_executable_schema(
    type_defs, convert_names_case = True
)

# Load the GraphQL user interface
@app.route("/graphql", methods=["GET"])
def graphql_playground():
    return PLAYGROUND_HTML, 200

# Endpoint for clients to run queries and mutations
@app.route("/graphql", methods=["POST"])
def graphql_server():
    data = request.get_json()
    success, result = graphql_sync(
        schema,
        data,
        context_value=request,
        debug=app.debug
    )
    status_code = 200 if success else 400
    return jsonify(result), status_code