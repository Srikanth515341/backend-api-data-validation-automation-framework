class ResponseValidator:

    @staticmethod
    def validate_status_code(response, expected_code):
        assert response.status_code == expected_code, \
            f"Expected status code {expected_code}, but got {response.status_code}"

    @staticmethod
    def validate_key_exists(response_json, key):
        assert key in response_json, f"Expected key '{key}' not found in response"

    @staticmethod
    def validate_field_value(response_json, key, expected_value):
        assert response_json.get(key) == expected_value, \
            f"Expected '{key}' to be '{expected_value}', but got '{response_json.get(key)}'"

    @staticmethod
    def validate_response_not_empty(response_json):
        assert response_json is not None, "Response body is empty"
        assert response_json != "", "Response body is empty"

    @staticmethod
    def validate_list_response(response_json):
        assert isinstance(response_json, list), f"Expected list response, but got {type(response_json)}"
        assert len(response_json) > 0, "Expected non-empty list response"