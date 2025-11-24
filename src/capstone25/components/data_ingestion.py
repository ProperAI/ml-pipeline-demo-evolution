
import os
from pathlib import Path
import requests
from kaggle.api.kaggle_api_extended import KaggleApi
# from loguru import logger
from capstone25.utils.logger_setup import get_logger

logger = get_logger()


class DataIngestion:
    def __init__(self, config, mode='local'):
        self.mode = mode
        self.config = config.data_ingestion[mode]
        self.paths = config.paths[mode]

        self.data_dir = (
            Path(self.paths.base) /
            self.paths.artifacts /
            "data" /
            "raw"
        )
    
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.target_file_path = self.data_dir / self.config.relative_data_file
    
    
    def download_dataset(self):
        source = self.config.get('dataset_source', 'kaggle')

        if source == 'kaggle':
            self._download_from_kaggle()
        elif source == 'url':
            self._download_from_url()
        else:
            raise ValueError(f"Unsupported dataset source: {source}")

    
    def _download_from_kaggle(self):
        dataset = self.config.kaggle_dataset
        # download_path = self.path_config.data_dir
        kaggle_token_path = self.config.get('kaggle_token_path', None) #'get' will return None if missing, instead of error... ok?

        if kaggle_token_path:
            os.environ['KAGGLE_CONFIG_DIR'] = kaggle_token_path
        
        logger.info(f"Downloading Kaggle dataset '{dataset}' to: {self.data_dir}")

        api = KaggleApi()
        api.authenticate()
        api.dataset_download_files(dataset, path=str(self.data_dir), unzip=True)
        
        logger.info(f'Kaggle dataset downloaded to {self.data_dir}')

   
    def _download_from_url(self):
        dataset_url = self.config.dataset_url
        # target_path = os.path.join(self.path_config['data_dir'], self.config['relative_data_file'])

        response = requests.get(dataset_url)
        response.raise_for_status()

        with open(self.target_file_path, 'wb') as f:
            f.write(response.content)
        
        logger.info(f'Downloaded dataset from url to {self.target_file_path}')

    def run(self):
        self.download_dataset()
