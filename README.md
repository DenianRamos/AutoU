# AutoU - Classificação e Resposta Automática de Emails

[![Python](https://img.shields.io/badge/python-3.11-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-%2300ACC1.svg?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

---

## Visão Geral

Este projeto entrega uma aplicação web para automatizar a classificação de emails em duas categorias — Produtivo ou Improdutivo — e sugerir respostas automáticas relevantes. Foi desenvolvida para o desafio prático da AutoU, visando liberar a equipe de atendimento financeiro de tarefas manuais que consomem tempo.

---

## Funcionalidades

- Upload de arquivos `.txt` ou `.pdf` contendo emails, ou inserção direta do texto;
- Classificação dos emails em "Produtivo" ou "Improdutivo" usando pré-processamento e regras simples;
- Geração de respostas automáticas indicadas conforme a categoria do email;
- Interface web simples e responsiva para interação intuitiva;
- Container Docker para facilitar deployment.

---

## Tecnologias

- Python 3.11
- FastAPI (API backend)
- PyPDF2 (extração de texto PDF)
- Uvicorn (servidor ASGI)
- Docker (containerização)



