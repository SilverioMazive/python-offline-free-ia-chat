# Generic AI Inference Server (GGUF)

Este projeto consiste em um servidor de inferência de alto desempenho para modelos de linguagem (LLM) no formato GGUF. Foi otimizado para rodar em arquiteturas de CPU com recursos limitados, como uma VPS de 4GB de RAM.

## Objetivo
Transformar uma VPS comum em um endpoint de inteligência artificial generativa. O servidor é totalmente dinâmico, o que significa que o comportamento da IA (como extração de dados, análise estatística ou tradução) é definido pelo utilizador no momento da chamada da API através do parâmetro de instrução.

## Tecnologias
- Modelo Base: Qwen 2.5 1.5B Instruct (Quantização Q4_K_M)
- Engine de Inferência: llama-cpp-python
- Framework Web: Flask
- Infraestrutura: Recomendado Ubuntu 22.04+ com 4GB RAM e Docker

## Estrutura do Projeto
- `main.py`: Servidor de produção (API Dinâmica).
- `playground.py`: Script de teste local para treinamento e experimentação.
- `requirements.txt`: Lista de dependências necessárias.
- `Dockerfile`: Configuração para deploy isolado e resiliente.
- `qwen2.5-1.5b-instruct-q4_k_m.gguf`: Arquivo do modelo.

---

## Opção 1: Deploy com Docker (Recomendado)

Esta é a opção mais segura e estável para produção, pois garante que o servidor reinicie automaticamente em caso de falhas ou reinicialização da VPS.

### 1. Instalar Docker (caso não tenha)
```bash
sudo apt update && sudo apt install docker.io -y
sudo systemctl start docker
sudo systemctl enable docker
```

### 2. Construir a Imagem (Tudo empacotado)
Certifique-se de que o modelo `.gguf` está na raiz do projeto antes de rodar:
```bash
docker build -t ai-server-completo .
```

### 3. Executar o Container
```bash
docker run -d \
  --name meu-bot-ai \
  -p 9132:9132 \
  --restart always \
  ai-server-completo
```

### 4. Gestão do Container
- **Ver logs:** `docker logs -f meu-bot-ai`
- **Parar:** `docker stop meu-bot-ai`
- **Reiniciar:** `docker restart meu-bot-ai`

---

## Opção 2: Instalação Manual (Desenvolvimento)

### 1. Preparar o Servidor
```bash
sudo apt update
sudo apt install build-essential python3-dev python3.12-venv cmake wget zip -y

mkdir ai_server && cd ai_server
python3 -m venv venv
source venv/bin/activate

pip install --upgrade pip
pip install llama-cpp-python flask
```

### 2. Download do Modelo
```bash
wget https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/main/qwen2.5-1.5b-instruct-q4_k_m.gguf
```

### 3. Executar Manualmente
```bash
nohup python3 main.py > main.log 2>&1 &
```

---

## Exemplo de Uso (API Curl)

O endpoint principal é `POST /v1/processar`.

```bash
curl -X POST http://localhost:9132/v1/processar \
     -H "Content-Type: application/json" \
     -d '{
       "instrucao": "Analise a lista de alunos e retorne um JSON estrito com os campos: {alunos: [], total_alunos: , sexo_masculino_percentagem: }.",
       "entrada": "Na turma C temos o João, a Maria, o Ricardo, o Paulo e a Ana.",
       "temperatura": 0.1
     }'
```

## Formato da Resposta
O servidor retornará o resultado processado e as métricas de performance da VPS:
```json
{
  "resposta": "Conteúdo gerado pela IA",
  "stats": {
    "modelo": "Qwen-2.5-1.5B",
    "tempo": "1.45s",
    "tokens_gerados": 52
  }
}
```

## Segurança
- **Isolamento:** O uso de Docker impede que dependências do sistema interfiram na aplicação.
- **Auto-Restart:** Configurado para manter o serviço 24/7.
- **Porta Customizada:** Porta **9132** para evitar varreduras padrão.