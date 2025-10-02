"""
AutoU Email Classifier - Backend API
Sistema de classificação inteligente de emails usando IA
"""

from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from pydantic import BaseModel
from typing import Optional
import logging
import uvicorn
import os

from backend.services.ai_service import AIService
from backend.services.file_service import FileService
from backend.models.email import EmailRequest, EmailResponse

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Criar instância da aplicação
app = FastAPI(
    title="AutoU - Classificação de Emails",
    description="Sistema de classificação automática de emails usando IA",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configurar arquivos estáticos e templates
app.mount("/static", StaticFiles(directory="frontend/static"), name="static")
templates = Jinja2Templates(directory="frontend/templates")

# Inicializar serviços
ai_service = AIService()
file_service = FileService()

@app.get("/", response_class=HTMLResponse)
async def main(request: Request):
    """Página principal da aplicação"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/process_email", response_model=EmailResponse)
async def process_email(
    request: Request,
    file: Optional[UploadFile] = File(None),
    email_text: Optional[str] = Form(None)
):
    """
    Processa um email e retorna a classificação e resposta sugerida
    """
    try:
        # Determinar fonte do conteúdo
        if file:
            logger.info(f"Processando arquivo: {file.filename}")
            content = await file_service.extract_text_from_file(file)
        elif email_text:
            logger.info("Processando texto direto")
            content = email_text.strip()
        else:
            raise HTTPException(
                status_code=400,
                detail="É necessário fornecer um arquivo ou texto do email"
            )
        
        if len(content.strip()) < 10:
            raise HTTPException(
                status_code=400,
                detail="Conteúdo muito curto para análise"
            )
        
        # Processar com IA
        result = await ai_service.classify_email(content)
        
        logger.info(f"Email classificado como: {result['category']} ({result['confidence']:.2f})")
        
        return EmailResponse(**result)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Erro ao processar email: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro interno: {str(e)}")

@app.get("/api/health")
async def health_check():
    """Endpoint para verificar a saúde da aplicação"""
    return {
        "status": "healthy",
        "message": "AutoU AI Email Classifier está funcionando!",
        "version": "1.0.0",
        "features": [
            "Classificação com IA via Hugging Face",
            "Upload de arquivos PDF e TXT", 
            "Geração de respostas personalizadas",
            "Interface web responsiva"
        ]
    }

@app.get("/api/stats")
async def get_stats():
    """Endpoint com estatísticas básicas"""
    return {
        "categories": ["Produtivo", "Improdutivo"],
        "supported_formats": [".txt", ".pdf"],
        "ai_model": "neuralmind/bert-base-portuguese-cased",
        "max_file_size": "10MB"
    }

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)