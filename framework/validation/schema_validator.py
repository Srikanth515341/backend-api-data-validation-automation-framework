import json
from jsonschema import validate
from pathlib import Path


class SchemaValidator:

    @staticmethod
    def validate_schema(schema_file, response_data):

        schema_path = Path(__file__).resolve().parents[2] / "schemas" / schema_file

        with open(schema_path, "r") as file:
            schema = json.load(file)

        validate(instance=response_data, schema=schema)