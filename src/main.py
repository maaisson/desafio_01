import os
from etl import run_pipeline

def main():
    """Ponto de entrada do Script. Define os caminhos e executa o pipeline ETL."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(base_dir, '..', 'data', 'input', 'funcionarios.csv')
    output_path = os.path.join(base_dir, '..', 'data', 'output')
    
    run_pipeline(input_path, output_path)

if __name__ == "__main__":
    main()
    