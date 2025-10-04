"""
Teste rápido para verificar se a API key está carregando 
"""

import os
from dotenv import load_dotenv

# Carregar .env ( )
load_dotenv()

# Verificar API key
api_key = os.environ.get('HF_API_TOKEN')
print(f"API Key carregada: {api_key[:10]}..." if api_key != 'hf_demo' else " API Key não configurada")
print(f"Status: {'Configurada' if api_key != 'hf_demo' else ' Usar arquivo .env'}")

# Verificar outras variáveis
print(f"DEBUG: {os.environ.get('DEBUG', 'False')}")
print(f"PORT: {os.environ.get('PORT', '8000')}")