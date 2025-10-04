"""
Teste básico da API AutoU Email Classifier
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """Testa o endpoint de saúde!"""
    try:
        response = requests.get(f"{BASE_URL}/api/health")
        print(f"Health Check: {response.status_code} - {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Erro no health check: {e}")
        return False

def test_email_classification():
    """Testa a classificação de email"""
    test_cases = [
        {
            "email": "Preciso de ajuda com minha conta bancária que está bloqueada",
            "expected": "Produtivo"
        },
        {
            "email": "Muito obrigado pelo excelente atendimento da equipe!",
            "expected": "Improdutivo"
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        try:
            data = {"email_text": case["email"]}
            response = requests.post(f"{BASE_URL}/process_email", data=data)
            
            if response.status_code == 200:
                result = response.json()
                print(f"\nTeste {i}:")
                print(f"Email: {case['email'][:50]}...")
                print(f"Esperado: {case['expected']}")
                print(f"Resultado: {result['category']}")
                print(f"Confiança: {result['confidence']}")
                print(f"Resposta: {result['suggested_response'][:100]}...")
                print("Sucesso" if result['category'] == case['expected'] else "Classificação diferente")
            else:
                print(f"Erro no teste {i}: {response.status_code}")
                
        except Exception as e:
            print(f"Erro no teste {i}: {e}")

def test_stats():
    """Testa o endpoint de estatísticas"""
    try:
        response = requests.get(f"{BASE_URL}/api/stats")
        print(f"\nEstatísticas: {response.status_code}")
        if response.status_code == 200:
            stats = response.json()
            print(json.dumps(stats, indent=2, ensure_ascii=False))
    except Exception as e:
        print(f"Erro nas estatísticas: {e}")

if __name__ == "__main__":
    print("Executando testes da API AutoU...")
    
    if test_health():
        print("API está funcionando! :)")
        test_email_classification()
        test_stats()
    else:
        print(" API não está disponível. provavelmente não esta rodando na porta 8000")

    print("Testes concluídos!")