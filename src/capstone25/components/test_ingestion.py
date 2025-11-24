
from box import ConfigBox
import yaml
from data_ingestion import DataIngestion
from capstone25.utils.common import read_yaml
from pathlib import Path

# def read_yaml_config(path='config/config.yaml'):
#     with open(path, 'r') as f:
#         return ConfigBox(yaml.safe_load(f))

if __name__ == '__main__':
    config = read_yaml(Path('config/config.yaml'))
    ingestion = DataIngestion(config=config, mode=config['mode'])
    ingestion.run()
