# Generic AI Inference Server (GGUF)

Este projeto consiste em um servidor de inferência de alto desempenho para modelos de linguagem (LLM) no formato GGUF. Foi otimizado para rodar em arquiteturas de CPU com recursos limitados, como uma VPS de 4GB de RAM.

## Objetivo
Transformar uma VPS comum em um endpoint de inteligência artificial generativa. O servidor é totalmente dinâmico, o que significa que o comportamento da IA (como extração de dados, análise estatística ou tradução) é definido pelo utilizador no momento da chamada da API através do parâmetro de instrução.

## Tecnologias
- Modelo Base: Qwen 2.5 1.5B Instruct (Quantização Q4_K_M)
- Engine de Inferência: llama-cpp-python
- Framework Web: Flask
- Infraestrutura: Recomendado Ubuntu 22.04+ com 4GB RAM

## Estrutura do Projeto
- `main.py`: Servidor de produção (API Dinâmica).
- `playground.py`: Script de teste local para treinamento e experimentação.
- `requirements.txt`: Lista de dependências necessárias.
- `qwen2.5-1.5b-instruct-q4_k_m.gguf`: Arquivo do modelo (deve ser baixado separadamente).

## Instalação e Configuração

### 1. Preparar o Servidor
```bash
sudo apt update
sudo apt install build-essential python3-dev python3.12-venv cmake wget zip -y

mkdir ai_server && cd ai_server
python3 -m venv venv
source venv/bin/activate

pip install --upgrade pip
pip install llama-cpp-python flask huggingface_hub
```

### 2. Download do Modelo
```bash
wget https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/main/qwen2.5-1.5b-instruct-q4_k_m.gguf
```

Se quiser um modelo superior como o 3B use o link e altere o nome do modelo em main.py e playground.py de MODEL_PATH = "./qwen2.5-1.5b-instruct-q4_k_m.gguf" para MODEL_PATH = "./qwen2.5-3b-instruct-q4_k_m.gguf"

```bash
wget https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF/resolve/main/qwen2.5-3b-instruct-q4_k_m.gguf
```

## Como Executar e Gerir

### Iniciar o Servidor
Para rodar em segundo plano e manter o serviço ativo após fechar o terminal:
```bash
nohup python3 main.py > main.log 2>&1 &
```

### Parar e Reiniciar
Caso precise atualizar o código ou interromper o serviço:
```bash
# Para parar o servidor
pkill -f main.py

# Para reiniciar (limpando o log anterior)
pkill -f main.py && > main.log && nohup python3 main.py > main.log 2>&1 &
```

### Monitorar Logs em Tempo Real
```bash
tail -f main.log
```

## Exemplo de Uso (API Curl)

O endpoint principal é `POST /v1/processar`. Abaixo, um exemplo de extração de dados estatísticos de uma turma escolar:

```bash
curl -X POST http://SEU_IP:9132/v1/processar \
     -H "Content-Type: application/json" \
     -d '{
       "instrucao": "Analise a lista de alunos e retorne um JSON estrito com os campos: {alunos: [], total_alunos: , sexo_masculino_percentagem: }. Calcule a percentagem com base no total.",
       "entrada": "Na turma C temos o João, a Maria, o Ricardo, o Paulo e a Ana.",
       "temperatura": 0.1
     }'
```

## Formato da Resposta
O servidor retornará o resultado processado e as métricas de performance da VPS:
```json
{
  "resposta": {
    "alunos": ["João", "Maria", "Ricardo", "Paulo", "Ana"],
    "total_alunos": 5,
    "sexo_masculino_percentagem": "60%"
  },
  "stats": {
    "modelo": "Qwen-2.5-1.5B",
    "tempo": "1.45s",
    "tokens_gerados": 52
  }
}
```

## Segurança
- O arquivo `.gitignore` está configurado para não subir ficheiros pesados (`.gguf`) ou ambientes locais (`venv/`).
- Porta customizada (**9132**) para evitar ataques automatizados em portas padrão.