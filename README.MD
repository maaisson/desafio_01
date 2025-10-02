# Pipeline de ETL para Análise de Bônus de Funcionários

Este projeto implementa um pipeline de ETL (Extração, Transformação e Carga) em Python para processar dados de funcionários a partir de um arquivo CSV. O objetivo é validar os registros, calcular um bônus anual e gerar relatórios analíticos.

## ✅ Funcionalidades
Extração de Dados: Lê dados de funcionários de um arquivo funcionarios.csv.

Validação Robusta: Utiliza Pydantic para validar cada registro com base em regras de negócio predefinidas (tipos de dados, valores permitidos, formatos, etc.).

Separação de Dados: Registros válidos e inválidos são separados e tratados em fluxos diferentes.

Cálculo de Bônus: Para cada funcionário válido, calcula um bônus final com base em uma fórmula.

Geração de Relatórios:

relatorio_individual.csv: Contém os dados dos funcionários válidos com o bônus calculado.

erros.csv: Lista os registros que falharam na validação e o motivo do erro.

kpis.json: Gera um resumo com métricas de negócio (KPIs), como total de bônus, contagem por área e top 3 funcionários.

Logging e Monitoramento: Utiliza decorators para registrar o início, fim e tempo de execução de cada etapa do pipeline.

## 🛠️ Tecnologias Utilizadas
Python 3.10+

Pandas: Para manipulação e análise de dados de forma eficiente.

Pydantic: Para validação de dados rigorosa e declarativa.

## 📁 Estrutura do Projeto
```etl-python/
├── .gitignore
├── requirements.txt
├── data/
│   ├── input/
│   │   └── funcionarios.csv   <-- ARQUIVO DE ENTRADA
│   └── output/                <-- ARQUIVOS DE SAÍDA GERADOS AQUI
└── src/
    ├── __init__.py
    ├── utils/
    │   ├── __init__.py
    │   └── decorators.py      # Decorators para logging e performance
    ├── models/
    │   ├── __init__.py
    │   └── employee_model.py  # Modelo Pydantic para validação
    ├── etl.py                 # Lógica principal de Extract, Transform, Load
    └── main.py                # Ponto de entrada para execução do pipeline
```
## 🚀 Como Executar
Siga os passos abaixo para configurar e executar o projeto.

1. Pré-requisitos
Python 3.10 ou superior

pip (gerenciador de pacotes do Python)

2. Clonar o Repositório
```
git clone <url-do-seu-repositorio>
cd etl-python
``` 
3. Configurar o Ambiente Virtual
É uma boa prática usar um ambiente virtual para isolar as dependências do projeto.

### Criar o ambiente virtual
```
python -m venv .venv
```

### Ativar o ambiente virtual
#### No Windows:
```
.venv\Scripts\activate
```
#### No macOS/Linux:
```
source .venv/bin/activate
```

4. Instalar as Dependências
Instale todas as bibliotecas necessárias listadas no arquivo requirements.txt.

```
pip install -r requirements.txt
```


5. Preparar o Arquivo de Entrada
Coloque o seu arquivo de dados na pasta data/input/.

O arquivo deve se chamar funcionarios.csv.

6. Executar o Pipeline
Execute o script principal a partir da pasta raiz do projeto (etl-python/).
``` 
python src/main.py
```
O terminal exibirá os logs de execução de cada etapa do pipeline.

## 📊 Entradas e Saídas

### Arquivo de Entrada

-   **Localização**: `data/input/funcionarios.csv`
-   **Formato**: CSV com as seguintes colunas:
```
| Coluna             | Tipo de Dado | Descrição                                    |
|--------------------|--------------|----------------------------------------------|
| 'id'               | Inteiro      | Identificador único do funcionário.          |
| 'nome'             | Texto        | Nome do funcionário.                         |
| 'area'             | Texto        | Área de atuação (ex: "Vendas", "TI").        |
| 'salario'          | Numérico     | Salário base do funcionário.                 |
| 'bonus_percentual' | Numérico     | Percentual de bônus (valor entre 0.0 e 1.0). |
```

### 📤 Saídas (Resultados)

Os resultados serão gerados na pasta `data/output/`.
```
| Arquivo                      | Descrição                                                                                                                                                                                                                                                        |
|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `relatorio_individual.csv`   | Contém os dados de todos os funcionários que passaram na validação, com a coluna adicional `bonus_final` calculada.                                                                                                                                                    |
| `erros.csv`                  | Contém os dados de todos os registros que falharam na validação, com a coluna adicional `motivo_erro` explicando a causa da falha.                                                                                                                                    |
| `kpis.json`                  | Um arquivo JSON com um resumo de métricas de negócio (KPIs):
                               |  **quantidade_funcionarios_por_area**: Contagem de funcionários em cada área. 
                               |  **media_salario_por_area**: Média salarial por área.
                               |  **bonus_total_geral**: Soma de todos os bônus pagos.
                               |  **top_3_funcionarios_maior_bonus**: Lista com os 3 funcionários que receberam o maior bônus. |
```

## ⚙️ Detalhes da Implementação
main.py: Orquestra a chamada do pipeline, definindo os caminhos de entrada e saída.

etl.py: Contém as funções principais do pipeline, separadas em extract_data, transform_data e load_data.

models/employee_model.py: Centraliza todas as regras de negócio para um "funcionário válido" usando um modelo Pydantic.

utils/decorators.py: Fornece o decorator @log_execution para adicionar funcionalidades de logging e monitoramento de performance de forma limpa e reutilizável.