import os 
import zipfile

from mlProject import logger

from mlProject.entity.config_entity import DataIngestionConfig
import pandas as pd


class DataValidation:
    def __init__(self,config):
        self.config = config
        
        
    def validate_all_columns(self)->bool:
        try:
            validation_status = None
            
            data = pd.read_csv(self.config.unzip_dir)
            all_columns = list(data.columns)
            
            all_schema = self.config.all_schema
            
            for column in all_schema:
                if column in all_columns:
                    logger.info(f"Column:{column} is present in the data")
                    validation_status = True
                else:
                    logger.info(f"Column:{column} is not present in the data")
                    validation_status = False
                    
            return validation_status
        
        except Exception as e:
            raise e