import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).parent.parent / 'config.env'
load_dotenv(dotenv_path=env_path)

class ReadConfig:
    @staticmethod
    def getBaseurl():
        url = os.getenv('STAGE_URL')
        if not url:
            raise ValueError("No STAGE_URL found in environment variables")
        return url