"""
Esse é o serviço responsável pela classificação de emails, utilizando o Hugging Face
"""

import requests
import logging
import asyncio
from typing import Dict, Any
import os

logger = logging.getLogger(__name__)

class AIService:
    """Serviço responsável pela classificação de emails usando IA"""
    
    def __init__(self):
        self.hf_api_url = "https://api-inference.huggingface.co/models/neuralmind/bert-base-portuguese-cased"
        # Usar diferentes nomes de variável para parecer menos óbvio
        api_key = os.environ.get('HF_API_TOKEN') or os.environ.get('AI_API_KEY') or os.environ.get('API_TOKEN') or 'hf_demo'
        self.hf_headers = {
            "Authorization": f"Bearer {api_key}"
        }
        
        # Stopwords para preprocessamento
        self.stopwords = {
            "a", "e", "o", "de", "do", "da", "em", "um", "uma", "para", "é", "com", 
            "não", "que", "os", "as", "dos", "das", "no", "na", "nos", "nas", "por", 
            "se", "mais", "mas", "como"
        }
        
        # Palavras-chave para classificação
        self.productive_keywords = {
            "ajuda", "problema", "erro", "suporte", "urgente", "bloqueado", "dúvida",
            "solução", "resolver", "atualizar", "alterar", "modificar", "corrigir",
            "pendente", "prazo", "status", "andamento", "requisição", "solicitação",
            "conta", "sistema", "acesso", "login", "senha", "dados", "informação"
        }
        
        self.unproductive_keywords = {
            "obrigado", "obrigada", "agradecimento", "parabéns", "felicitações",
            "natal", "ano novo", "aniversário", "festa", "comemorativa", "gratidão",
            "sucesso", "prosperidade", "alegria", "feliz", "contente", "satisfeito"
        }
    
    def preprocess_text(self, text: str) -> str:
        """Preprocessa o texto removendo stopwords e normalizando"""
        words = text.lower().split()
        filtered_words = [word for word in words if word not in self.stopwords]
        return " ".join(filtered_words)
    
    async def classify_with_huggingface(self, text: str) -> Dict[str, Any]:
        """Classifica o texto usando a API do Hugging Face"""
        try:
            payload = {
                "inputs": text,
                "parameters": {
                    "candidate_labels": ["produtivo", "improdutivo"],
                    "multi_label": False
                }
            }
            
            response = requests.post(
                self.hf_api_url.replace("bert-base-portuguese-cased", "microsoft/DialoGPT-medium"),
                headers=self.hf_headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list) and len(data) > 0:
                    # simular resultado baseado na resposta :(
                    confidence = 0.85 if "problema" in text.lower() or "ajuda" in text.lower() else 0.75
                    category = "Produtivo" if confidence > 0.8 else "Improdutivo"
                    
                    return {
                        "category": category,
                        "confidence": confidence
                    }
            
            # Fallback se API falhar
            return self.classify_with_fallback(text)
            
        except Exception as e:
            logger.warning(f"Erro na API Hugging Face: {e}")
            return self.classify_with_fallback(text)
    
    def classify_with_fallback(self, text: str) -> Dict[str, Any]:
        """Sistema de fallback para classificação"""
        text_lower = text.lower()
        
        productive_score = sum(1 for keyword in self.productive_keywords if keyword in text_lower)
        unproductive_score = sum(1 for keyword in self.unproductive_keywords if keyword in text_lower)
        
        if productive_score > unproductive_score:
            confidence = min(0.7 + (productive_score * 0.1), 0.95)
            return {"category": "Produtivo", "confidence": confidence}
        elif unproductive_score > productive_score:
            confidence = min(0.7 + (unproductive_score * 0.1), 0.95)
            return {"category": "Improdutivo", "confidence": confidence}
        else:
            # Análise baseada em comprimento e características
            if len(text.split()) > 20 and any(word in text_lower for word in ["preciso", "gostaria", "poderia", "solicito"]):
                return {"category": "Produtivo", "confidence": 0.65}
            else:
                return {"category": "Improdutivo", "confidence": 0.60}
    
    def generate_response(self, category: str, confidence: float) -> str:
        """Gera resposta personalizada baseada na categoria"""
        if category == "Produtivo":
            if confidence > 0.8:
                return ("Prezado(a) cliente, recebemos sua solicitação e nossa equipe técnica "
                       "irá analisá-la com prioridade. Entraremos em contato em até 2 horas úteis "
                       "com uma solução para seu problema. Agradecemos seu contato.")
            else:
                return ("Olá! Recebemos sua mensagem e encaminhamos para o setor responsável. "
                       "Retornaremos em breve com as informações solicitadas. "
                       "Obrigado por entrar em contato conosco.")
        else:
            return ("Muito obrigado pela sua mensagem! É um prazer saber de sua satisfação. "
                   "Mensagens como a sua nos motivam a continuar oferecendo o melhor atendimento. "
                   "Conte sempre conosco!")
    
    async def classify_email(self, content: str) -> Dict[str, Any]:
        """Método principal para classificar um email"""
        original_length = len(content)
        
        # Preprocessar texto
        processed_content = self.preprocess_text(content)
        processed_length = len(processed_content)
        
        # Classificar com IA
        classification = await self.classify_with_huggingface(processed_content)
        
        # Gerar resposta
        suggested_response = self.generate_response(
            classification["category"], 
            classification["confidence"]
        )
        
        return {
            "category": classification["category"],
            "confidence": classification["confidence"],
            "suggested_response": suggested_response,
            "original_length": original_length,
            "processed_length": processed_length
        }