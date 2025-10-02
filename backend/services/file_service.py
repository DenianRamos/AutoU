"""
Serviço para manipulação de arquivos
"""

import PyPDF2
from fastapi import UploadFile, HTTPException
from io import BytesIO
import logging

logger = logging.getLogger(__name__)

class FileService:
    """Serviço responsável pelo processamento de arquivos"""
    
    def __init__(self):
        self.max_file_size = 10 * 1024 * 1024  # 10MB
        self.allowed_extensions = {'.txt', '.pdf'}
    
    def validate_file(self, file: UploadFile) -> None:
        """Valida se o arquivo atende aos critérios"""
        if not file.filename:
            raise HTTPException(status_code=400, detail="Nome do arquivo é obrigatório")
        
        # Verificar extensão
        extension = '.' + file.filename.split('.')[-1].lower()
        if extension not in self.allowed_extensions:
            raise HTTPException(
                status_code=400, 
                detail=f"Formato não suportado. Use: {', '.join(self.allowed_extensions)}"
            )
        
        # Verificar tamanho (se disponível)
        if hasattr(file, 'size') and file.size and file.size > self.max_file_size:
            raise HTTPException(
                status_code=400,
                detail=f"Arquivo muito grande. Máximo: {self.max_file_size // (1024*1024)}MB"
            )
    
    async def extract_text_from_pdf(self, file_content: bytes) -> str:
        """Extrai texto de um arquivo PDF"""
        try:
            pdf_reader = PyPDF2.PdfReader(BytesIO(file_content))
            text = ""
            
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            
            if not text.strip():
                raise HTTPException(
                    status_code=400,
                    detail="Não foi possível extrair texto do PDF. Verifique se o arquivo não está protegido."
                )
            
            return text.strip()
            
        except Exception as e:
            logger.error(f"Erro ao processar PDF: {str(e)}")
            raise HTTPException(
                status_code=400,
                detail="Erro ao processar arquivo PDF. Verifique se o arquivo não está corrompido."
            )
    
    async def extract_text_from_txt(self, file_content: bytes) -> str:
        """Extrai texto de um arquivo TXT"""
        try:
            # Tentar diferentes encodings
            encodings = ['utf-8', 'latin-1', 'cp1252']
            
            for encoding in encodings:
                try:
                    text = file_content.decode(encoding)
                    return text.strip()
                except UnicodeDecodeError:
                    continue
            
            raise HTTPException(
                status_code=400,
                detail="Não foi possível decodificar o arquivo de texto. Verifique a codificação."
            )
            
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Erro ao processar TXT: {str(e)}")
            raise HTTPException(
                status_code=400,
                detail="Erro ao processar arquivo de texto."
            )
    
    async def extract_text_from_file(self, file: UploadFile) -> str:
        """Método principal para extrair texto de qualquer arquivo suportado"""
        # Validar arquivo
        self.validate_file(file)
        
        # Ler conteúdo
        file_content = await file.read()
        
        if not file_content:
            raise HTTPException(status_code=400, detail="Arquivo está vazio")
        
        # Determinar tipo e processar
        extension = '.' + file.filename.split('.')[-1].lower()
        
        if extension == '.pdf':
            return await self.extract_text_from_pdf(file_content)
        elif extension == '.txt':
            return await self.extract_text_from_txt(file_content)
        else:
            raise HTTPException(
                status_code=400,
                detail=f"Tipo de arquivo não suportado: {extension}"
            )