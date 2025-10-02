import logging
import functools
from pydantic import BaseModel, ValidationError
from typing import Type
import pandas as pd

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def log_execution(func):
    """Decorator to log the execution of a function."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logging.info(f"Iniciando execução de {func.__name__}")
        result = func(*args, **kwargs)
        logging.info(f"Finalizada execução de {func.__name__}")
        return result
    return wrapper

def validate_dataframe(model: Type[BaseModel]):
    """
    Decorator para validar cada linha de um DataFrame do Pandas
    contra um modelo Pydantic.
    Retorna dois DataFrames: um com dados válidos e outro com erros.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(df, *args, **kwargs):
            valid_rows = []
            invalid_rows = []

            for index, row in df.iterrows():
                try:                   
                    model.model_validate(row.to_dict())
                    valid_rows.append(row.to_dict())
                except ValidationError as e:                    
                    error_row = row.to_dict()
                    error_row['motivo_erro'] = str(e)
                    invalid_rows.append(error_row)
            
            valid_df = pd.DataFrame(valid_rows)
            invalid_df = pd.DataFrame(invalid_rows)

            return func(valid_df, invalid_df, *args, **kwargs)
        return wrapper
    return decorator
