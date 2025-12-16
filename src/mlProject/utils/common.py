import os 
from mlProject import logger
from box.exceptions import BoxValueError
import yaml
import json
import joblib
from typing import Any
from box import ConfigBox
#from ensure import ensure_annotations
from pathlib import Path


#@ensure_annotations
def read_yaml(path_to_yaml: Path) -> ConfigBox:
    """read yaml file and return as ConfigBox object
    
    Args :
        path_to_yaml (Path): path like input where yaml file is located
    
    Raises:
        BoxValueError: if yaml file is empty
        e: empty file
        
    Returns:
        ConfigBox: ConfigBox type object
    
    """
    
    try:
        with open(path_to_yaml, "r") as yaml_file:
            content = yaml.safe_load(yaml_file)
            logger.info(f"yaml file: {path_to_yaml} loaded successfully")
            return ConfigBox(content)
    except BoxValueError:
        raise BoxValueError(f"yaml file: {path_to_yaml} is empty")
    except Exception as e:
        raise e
    
    
#@ensure_annotations
def create_directories(path_to_directories: list[Path], verbose=True):
    """create list of directories
    
    Args:
        path_to_directories (list[Path]): list of path of directories
        verbose (bool, optional): logging info. Defaults to True.
    """
    
    for path_to_directory in path_to_directories:
        os.makedirs(path_to_directory, exist_ok=True)
        if verbose:
            logger.info(f"created directory at : {path_to_directory}")
            
            
#@ensure_annotations
def save_json(path:Path, data:dict):
    """
    save json data to a file
    
    Args:
        path (Path): path to the json file
        data (dict): data to be saved in json file

    """
    with open(path, "w") as json_file:
        json.dump(data, json_file, indent=4)
        
    logger.info(f"json file saved at : {path}")
    
#@ensure_annotations
def load_json(path:Path) -> ConfigBox:
    """load json files data
    

    Args:
        path (Path): path to json file

    Returns:
        ConfigBox: data as clsss attribute insted of dict
        
    """
    
    with open (path, "r") as f :
        content = json.load(f)
        
    logger.info(f"json file loaded successfully from : {path}")
    return ConfigBox(content)

#@ensure_annotations
def save_bin(data:Any, path:Path):
    """save binary file using joblib
    
    Args:
        data (Any): data to be saved
        path (Path): path to the binary file
    """
    
    joblib.dump(value=data, filename=path)
    logger.info(f"binary file saved at : {path}")
    
    
#@ensure_annotations
def load_bin(path:Path) -> Any:
    """load binary data

    Args:
        path (Path): load the data in binary

    Returns:
        Any: object store n binary file 
    """
    
    data = joblib.load(path)
    logger.info(f"binary file loaded from : {path}")
    return data

#@ensure_annotations
def get_size(path:Path) -> str:
    """get size in kb

    Args:
        path (Path): path of the file

    Returns:
        str: size in kb
    """
    
    size_in_kb = round(os.path.getsize(path)/1024)
    return f"~ {size_in_kb} KB"