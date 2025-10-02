# 🚀 AutoU AI - Classificação Inteligente de Emails

[![Python](https://img.shields.io/badge/python-3.11-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-%2300ACC1.svg?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)
[![AI](https://img.shields.io/badge/AI-Hugging%20Face-yellow)](https://huggingface.co/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

---

## 📋 Visão Geral

Uma aplicação web inteligente que utiliza **Inteligência Artificial** para automatizar a classificação de emails corporativos e gerar respostas personalizadas. Desenvolvida para o case prático da AutoU, esta solução visa otimizar o atendimento em empresas do setor financeiro.

### 🎯 Problema Resolvido
- **Classificação manual** de centenas de emails diários
- **Tempo perdido** com emails improdutivos  
- **Falta de padronização** nas respostas
- **Sobrecarga** da equipe de atendimento

---

## ✨ Funcionalidades

### 🤖 Inteligência Artificial
- **Classificação avançada** usando modelos BERT em português
- **Geração de respostas** contextualizadas e personalizadas
- **Análise de confiança** para cada classificação
- **Fallback inteligente** para casos de falha da IA

### 📁 Processamento de Arquivos
- Upload de arquivos **PDF** e **TXT**
- **Extração automática** de texto de documentos
- **Pré-processamento** com remoção de stopwords
- **Validação** de formatos e tamanhos

### 🎨 Interface Moderna
- Design **responsivo** e intuitivo
- **Feedback visual** em tempo real
- **Indicadores de confiança** 
- **Experiência** otimizada para usuários não-técnicos

### 📊 Categorias de Classificação
- **Produtivo**: Emails que requerem ação (suporte, dúvidas, problemas)
- **Improdutivo**: Emails informativos (agradecimentos, felicitações)

---

## 🛠 Tecnologias

### Backend
- **Python 3.11** - Linguagem principal
- **FastAPI** - Framework web moderno e rápido
- **Hugging Face API** - Modelos de IA para NLP
- **PyPDF2** - Extração de texto de PDFs
- **Uvicorn** - Servidor ASGI de alta performance

### Frontend
- **HTML5/CSS3** - Interface moderna
- **JavaScript ES6+** - Interatividade
- **Font Awesome** - Ícones profissionais
- **CSS Grid/Flexbox** - Layout responsivo

### DevOps
- **Docker** - Containerização
- **Requirements.txt** - Gestão de dependências
- **Logging** - Monitoramento e debug

---

## 🚀 Como Executar

### Opção 1: Docker (Recomendado)
```bash
# Clone o repositório
git clone https://github.com/seu-usuario/autou-email-classifier.git
cd autou-email-classifier

# Build da imagem
docker build -t autou-ai .

# Execute o container
docker run -p 8000:8000 autou-ai
```

### Opção 2: Instalação Local
```bash
# Clone o repositório
git clone https://github.com/seu-usuario/autou-email-classifier.git
cd autou-email-classifier

# Instale as dependências
pip install -r requirements.txt

# Execute a aplicação
python app.py
```

### 🌐 Acesso
Abra seu navegador em: `http://localhost:8000`

---

## 📡 API Endpoints

### Principais
- `GET /` - Interface web principal
- `POST /process_email` - Classificação de emails
- `GET /api/health` - Status da aplicação
- `GET /api/stats` - Estatísticas do sistema

### Exemplo de Uso da API
```bash
curl -X POST "http://localhost:8000/process_email" \
  -F "email_text=Preciso de ajuda com minha conta bancária"
```

---

## 🧠 Como Funciona a IA

### 1. Pré-processamento
- Normalização de texto (lowercase, remoção de acentos)
- Remoção de stopwords em português
- Limpeza de caracteres especiais

### 2. Classificação com IA
- Uso do modelo **BERT português** via Hugging Face
- Análise contextual do conteúdo
- Cálculo de score de confiança
- Fallback para classificação por palavras-chave

### 3. Geração de Resposta
- Análise do contexto original
- Geração personalizada baseada na categoria
- Respostas empáticas e profissionais
- Fallback para templates padrão

---

## 📊 Estrutura do Projeto
```
autou-email-classifier/
├── app.py              # Aplicação principal
├── requirements.txt    # Dependências Python
├── Dockerfile         # Configuração Docker
├── .dockerignore      # Arquivos ignorados pelo Docker
├── README.md          # Documentação
└── examples/          # Exemplos de emails para teste
```

---

## 🎯 Casos de Uso

### Emails Produtivos (Exemplos)
- "Preciso de suporte técnico com minha conta"
- "Qual o status da minha solicitação de crédito?"
- "Estou com problema para acessar o sistema"
- "Gostaria de atualizar meus dados cadastrais"

### Emails Improdutivos (Exemplos)
- "Obrigado pelo excelente atendimento!"
- "Feliz Natal para toda a equipe"
- "Parabéns pelos serviços prestados"
- "Desejo sucesso para a empresa"

---

## 🔧 Personalização

### Configurar Nova API de IA
```python
# Em app.py, altere as configurações
HF_API_URL = "sua-api-url"
HF_HEADERS = {"Authorization": "Bearer seu-token"}
```

### Adicionar Novas Categorias
```python
# Modifique as funções de classificação
def classify_with_ai(text):
    # Adicione lógica para novas categorias
    pass
```

---

## 📈 Próximas Melhorias

- [ ] **Treinamento personalizado** de modelos
- [ ] **Dashboard** com métricas e relatórios
- [ ] **API de feedback** para melhoria contínua
- [ ] **Integração** com sistemas de email (Gmail, Outlook)
- [ ] **Análise de sentimento** avançada
- [ ] **Suporte** a mais idiomas

---

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 👨‍💻 Autor

Desenvolvido com ❤️ para o case prático da AutoU

- **GitHub**: [@seu-usuario](https://github.com/seu-usuario)
- **LinkedIn**: [Seu Nome](https://linkedin.com/in/seu-nome)
- **Email**: seu.email@exemplo.com

---

## 🙏 Agradecimentos

- **AutoU** pela oportunidade do case prático
- **Hugging Face** pelos modelos de IA
- **FastAPI** pelo framework excepcional
- **Comunidade Python** pelo suporte

---

*"Automatizando o futuro, um email por vez"* 🚀



