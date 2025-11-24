from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DataIngestionConfig:
    root_dir: Path
    source_URL: str
    # local_data_file: Path
    relative_data_file: Path
    unzip_dir: Path
    mode: str

@dataclass(frozen=True)
class DataValidationConfig:
    pass
    # root_dir: Path
    # source_URL: str
    # local_data_file: Path
    # unzip_dir: Path
    # mode: str

@dataclass(frozen=True)
class ModelTrainerConfig:
    root_dir: Path
    train_data_path: Path
    test_data_path: Path
    model_name: str
    alpha: float
    l1_ratio: float
    target_column: str

# @dataclass(frozen=True)
# class ModelEvaluationConfig:

    