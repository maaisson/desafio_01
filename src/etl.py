import os
import pandas as pd
import json
from utils.decorators import log_execution
from models.employee_model import EmployeeModel

#Constante
BONUS_BASE = 1000

def extract_data(file_path: str) -> pd.DataFrame | None:
    """Extrai dados de arquivos CSV em um diretório e retorna um DataFrame do Pandas."""
    try:
        return pd.read_csv(file_path)
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {file_path}")
        return None
    except Exception as e:
        print(f"Erro ao ler o arquivo {file_path}: {e}")
        return None
    
def validate_data(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Valida os dados do DataFrame usando o modelo EmployeeModel."""
    valid_rows = []
    invalid_rows = []

    for index, row in df.iterrows():
        try:
            validated_model = EmployeeModel.model_validate(row.to_dict())
            valid_rows.append(validated_model.model_dump())
        except Exception as e:
            error_row = row.to_dict()           
            try:                
                error_details = json.loads(e.json())
                error_row['motivo_erro'] = ", ".join([f"{err['loc'][0]}: {err['msg']}" for err in error_details])
            except:
                error_row['motivo_erro'] = str(e)
            invalid_rows.append(error_row)
            
    return pd.DataFrame(valid_rows), pd.DataFrame(invalid_rows)

def calculate_bonus(df: pd.DataFrame) -> pd.DataFrame:
    """Calcula o bônus final para os funcionários com base no salário e percentual de bônus."""
    df['bonus_final'] = round(BONUS_BASE + (df['salario'] * df['bonus_percentual']), 2)
    return df

def transform_data(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Transforma os dados, calculando o bônus final."""
    if df is None or df.empty:
        return pd.DataFrame(), pd.DataFrame()
    
    valid_df, invalid_df = validate_data(df)
    
    if not valid_df.empty:
        valid_df = calculate_bonus(valid_df)
        
    return valid_df, invalid_df

def generate_kpis(df: pd.DataFrame) -> dict:
    """Gera um dicionários de KPIs a partir do DataFrame de funcionários válidos."""
    if df is None or df.empty:
        return {}
    
    kpis = {
        "total_funcionarios_por_area": df['area'].value_counts().to_dict(),
        "salario_medio_por_area": df.groupby('area')['salario'].mean().round(2).to_dict(),
        "bonus_total_geral": df['bonus_final'].sum().round(2).item(),
        "top_3_funcionarios_por_bonus": df.nlargest(3, 'bonus_final')[['nome', 'bonus_final']].to_dict(orient='records')
    }
    
    return kpis

def load_data(valid_df: pd.DataFrame, invalid_df: pd.DataFrame, output_dir: str) -> None:
    """Salva os DataFrames válidos e inválidos em arquivos CSV e JSON."""
    os.makedirs(output_dir, exist_ok=True)
    
    if not valid_df.empty:
       valid_df.to_csv(os.path.join(output_dir, 'relatorio_individual.csv'), index=False)
       valid_df.to_json(os.path.join(output_dir, 'relatorio_individual.json'), orient='records', indent=4)
    
    if not invalid_df.empty:
       invalid_df.to_csv(os.path.join(output_dir, 'erros.csv'), index=False)
       invalid_df.to_json(os.path.join(output_dir, 'erros.json'), orient='records', indent=4)
       
    kpis = generate_kpis(valid_df)
    with open(os.path.join(output_dir, 'kpis.json'), 'w', encoding='utf-8') as f:
        json.dump(kpis, f, indent=4, ensure_ascii=False)

@log_execution
def run_pipeline(input_path: str, output_path: str):
    """Orquestra a execução do pipeline ETL."""
    raw_df = extract_data(input_path)
    valid_employees_df, invalid_employees_df = transform_data(raw_df)
    load_data(valid_employees_df, invalid_employees_df, output_path)
