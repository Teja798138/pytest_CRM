import json
import pathlib

class ReadConfig:
    _config_data = None
    def _load_config():
        if ReadConfig._config_data is None:
            current_dir = pathlib.Path(__file__).parent
            project_root = current_dir.parent
            config_path = project_root / "config.json"
            with open(config_path, 'r') as f:
                ReadConfig._config_data = json.load(f)
        return ReadConfig._config_data
    
    @staticmethod
    def getBaseurl():
        return ReadConfig._load_config().get("stage_url")