# from capstone25 import logger
# from capstone25.pipeline.stage_01_data_ingestion import DataIngestionTrainingPipeline

from fastapi import FastAPI
from pydantic import BaseModel



STAGE_NAME = "data ingestion stage"

#
# try:
#     logger.info(f'********** starting stage {STAGE_NAME}........')
#     data_ingestion = DataIngestionTrainingPipeline()
#     data_ingestion.main(mode='local')
#     logger.info(f'********** Completed: stage {STAGE_NAME}........\n\n')
# except Exception as e:
#         logger.exception(e)
#         raise e


#FastAPI:
app = FastAPI(title="Capstone25 Backend", version="0.1")

# Health check endpoint
@app.get("/")
def home():
    return{"message": "Here is Model Server backend..."}

@app.get("/health")
def health():
    return {"status": "ok", "message": "Backend running"}

# Pydantic model for /ingest requests
class IngestRequest(BaseModel):
    source_url: str
    dataset_name: str

# Placeholder endpoint
@app.post("/ingest")
def ingest(data: IngestRequest):
    # For now, just echo the payload
    return {"received": data.source_url}
