from capstone25.config.configuration import ConfigurationManager
from capstone25.components.data_ingestion import ingest_data
from capstone25 import logger



STAGE_NAME = "data ingestion stage"

class DataIngestionTrainingPipeline:
    def __init__(self):
        pass

    def main(self, mode: str = 'local'):
        config = ConfigurationManager(mode = mode)
        ingestion_config = config.get_data_ingestion_config()
        data_ingestion = ingest_data(config=ingestion_config)
        data_ingestion.download_file()
        # data_ingestion.extract_zip_file()



if __name__ == '__main__':
    try:
        logger.info(f'********** starting stage {STAGE_NAME}........')
        obj= DataIngestionTrainingPipeline()
        obj.main()
        logger.info(f'********** Completed: stage {STAGE_NAME}........\n\n')

    except Exception as e:
        logger.exception(e)
        raise e
    