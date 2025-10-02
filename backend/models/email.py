"""
Modelos de dados para a API AutoU
"""

from pydantic import BaseModel
from typing import Optional

class EmailRequest(BaseModel):
    """Modelo para requisição de classificação de email"""
    content: str
    
class EmailResponse(BaseModel):
    """Modelo para resposta da classificação de email"""
    category: str
    confidence: float
    suggested_response: str
    original_length: int
    processed_length: int
    
class HealthResponse(BaseModel):
    """Modelo para resposta do health check"""
    status: str
    message: str
    version: str
    features: list[str]