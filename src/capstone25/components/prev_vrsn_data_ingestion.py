import requests
from pathlib import Path
from loguru import logger
import os
from kaggle.api.kaggle_api_extended import KaggleApi


class DataIngestion:
    def __init__(self, config):
        self.config = config.data_ingestion
        self.mode = config.get('mode', 'local')

    def download_dataset(self):  #gives option to grab from kaggle or local
        
    (dataset_name: str, download_path: str, kaggle_token_path: str = None):
        if kaggle_token_path:
            os.environ['KAGGLE_CONFIG_DIR'] = kaggle_token_path

        api = KaggleApi()
        api.authenticate()
        api.dataset_download_files(dataset_name, path=download_path, unzip=True)




    def ingest_data(config):
        # cfg = config.data_ingestion
        # cfg_resolved = config.resolved
        dataset_url = f"https://{config.root_dir}/{config.source_URL}"
        # local_path = cfg_resolved['base']
        # unzip_path = cfg_resolved['unzip_dir']0
        # Path(cfg['unzip_dir']).mkdir(parents=True, exist_ok=True)

        local_path = Path(config.relative_data_file)
        unzip_path = Path(config.unzip_dir)

        # create directory if it doesn't already exist
        Path(local_path).parent.mkdir(parents=True, exist_ok=True)

        response = requests.get(dataset_url)
        response.raise_for_status()
    
        # note file name specified in config.yaml

        with open(local_path, 'wb') as f:
            logger.info(f'jwk_debug: {local_path}')
            f.write(response.content)
        print(f"Dataset downloaded to {local_path}")
