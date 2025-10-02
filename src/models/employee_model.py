from pydantic import BaseModel, Field, field_validator
from typing import Literal

class EmployeeModel(BaseModel):
    id: int = Field(..., ge=0, description="ID do funcionário, deve ser um inteiro positivo.")
    nome: str = Field(..., min_length=1, description="Nome do funcionário, não pode ser vazio.")
    area: str = Field(..., description="Área do funcionário, deve ser uma das áreas válidas.")
    salario: float = Field(..., ge=0, description="Salário do funcionário, deve ser um número positivo.")
    bonus_percentual: float = Field(..., ge=0, le=1, description="Bônus percentual, deve estar entre 0 e 1.")
    
    @field_validator('nome')
    def nome_sem_numeros(cls, v):
        if any(char.isdigit() for char in v):
            raise ValueError('Nome do funcionário não pode conter números.')
        return v
    
    @field_validator('area')
    def area_valida(cls, v: str) -> str:
        AREAS_VALIDAS = ["Vendas", "TI", "Financeiro", "RH", "Operações"]
        if v not in AREAS_VALIDAS:
            raise ValueError(f'Área {v} é inválida. Deve ser uma das seguintes: {", ".join(AREAS_VALIDAS)}.')
        return v
