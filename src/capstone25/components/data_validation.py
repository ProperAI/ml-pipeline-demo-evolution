import os
import pandas as pd
from typing import Dict, Any
from capstone25.utils.logger_setup import get_logger

logger = get_logger()

###for jwkdev quick debugs:
def get_local_logger(level="DEBUG"):
    return get_logger(local_override_level="DEBUG")
logger=get_local_logger
### end of dev section, may be commented out


class DataValidation:
    """
    Performs basic validation on ingested data before transformation.
    Validations include schema match, missing values, duplicates, and basic stats.
    """

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.mode = config.mode
        self.raw_data_path = os.path.join(
            config.paths[mode].data, "raw", config.data_ingestion[self.mode].relative_data_file
        )
        self.validation_report_path = os.path.join(
            config.paths[mode].artifacts, "validation_report.csv"
        )

    def _check_file_exists(self):
        if not os.path.exists(self.raw_data_path):
            raise FileNotFoundError(f"Raw data file not found: {self.raw_data_path}")

    def _load_data(self) -> pd.DataFrame:
        self._check_file_exists()
        df = pd.read_csv(self.raw_data_path)
        logger.debug(f" Loaded raw data: {df.shape[0]} rows, {df.shape[1]} columns")
        return df

    def _check_missing_values(self, df: pd.DataFrame) -> Dict[str, float]:
        return df.isnull().mean().to_dict()

    def _check_duplicates(self, df: pd.DataFrame) -> int:
        return df.duplicated().sum()

    def _validate_schema(self, df: pd.DataFrame) -> Dict[str, Any]:
        expected_cols = self.config.data_validation.get("expected_columns", None)
        if expected_cols:
            missing = [c for c in expected_cols if c not in df.columns]
            extra = [c for c in df.columns if c not in expected_cols]
            return {"missing_columns": missing, "extra_columns": extra}
        return {}

    def run_validation(self) -> Dict[str, Any]:
        df = self._load_data()

        report = {
            "rows": df.shape[0],
            "cols": df.shape[1],
            "missing_ratio": self._check_missing_values(df),
            "duplicate_count": self._check_duplicates(df),
            "schema_check": self._validate_schema(df),
        }

        # Optional: write to artifacts
        pd.DataFrame.from_dict(report, orient="index").to_csv(
            self.validation_report_path
        )
        logger.debug(f"Validation report saved → {self.validation_report_path}")
        return report
