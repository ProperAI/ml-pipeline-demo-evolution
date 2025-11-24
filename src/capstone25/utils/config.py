from box import ConfigBox
from capstone25.utils.logger_setup import get_logger
import yaml
import os



def load_config(config_path="config/config.yaml"):
    logger = get_logger('DEBUG')
    
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)

    # Prefer env var override; fall back to what's in YAML
    mode = os.environ.get("CONFIG_MODE", config.get("mode", "local"))
    # config["resolved_mode"] = mode
    logger.debug(f"*Resolved mode: {mode}")

    paths = config["paths"][mode]
    logger.debug(f"*paths are: {paths}")

    # Compose full resolved paths using base + relative names
    artifact_path = os.path.join(paths["artifacts"],'')  #config["data_ingestion"]["artifacts"])
    logger.debug(f"*artifact_path is: {artifact_path}")

    unzip_dir = os.path.join(paths["artifacts"], config["data_ingestion"][mode]["unzip_dir"])
    logger.debug(f"*unzip_dir is: {unzip_dir}")

    ## jwk note: I think we mighjt be able to use one or other path selections here, above or below; maybe it's necessary to have above feed below?
    
    # Inject resolved paths back into config
    config["resolved"] = {
        "artifacts": artifact_path,
        "unzip_dir": unzip_dir,
        "logs": paths["logs"],
        "base": paths["base"]
    }

    logger.debug(f"*configBox(config)= {ConfigBox(config)}")
    return ConfigBox(config)
