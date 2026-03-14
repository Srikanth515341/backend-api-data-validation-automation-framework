import yaml
from pathlib import Path


class ConfigLoader:
    """
    Loads environment configuration from YAML files.
    """

    def __init__(self):
        self.config_path = Path(__file__).resolve().parents[2] / "config" / "env.yaml"
        self.settings_path = Path(__file__).resolve().parents[2] / "config" / "settings.yaml"

        self.env_config = self.load_yaml(self.config_path)
        self.settings_config = self.load_yaml(self.settings_path)

    def load_yaml(self, file_path):
        try:
            with open(file_path, "r") as file:
                return yaml.safe_load(file)
        except Exception as e:
            raise Exception(f"Error loading configuration file: {file_path} | {e}")

    def get_base_url(self):
        return self.env_config.get("base_url")

    def get_timeout(self):
        return self.env_config.get("timeout", 10)

    def get_environment(self):
        return self.env_config.get("environment")

    def get_settings(self):
        return self.settings_config