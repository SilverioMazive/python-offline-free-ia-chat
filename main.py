from flask import Flask, request, jsonify
from llama_cpp import Llama
import time

app = Flask(__name__)

# Configurações do Servidor
PORTA = 9132
MODEL_PATH = "./qwen2.5-1.5b-instruct-q4_k_m.gguf"

print(f"--- Iniciando Servidor de IA Dinâmico na porta {PORTA} ---")

# Inicialização do modelo (Contexto de 2048 para permitir prompts maiores)
llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=2048,
    n_threads=2,
    verbose=False
)

@app.route('/v1/processar', methods=['POST'])
def processar():
    dados = request.json

    # Parâmetros dinâmicos
    instrucao = dados.get('instrucao', 'Você é um assistente útil.')
    entrada = dados.get('entrada', '')
    temperatura = dados.get('temperatura', 0.1) # Permite ajustar criatividade via API

    if not entrada:
        return jsonify({"erro": "O campo 'entrada' não pode estar vazio."}), 400

    # Formatação ChatML (padrão do Qwen)
    prompt_final = f"<|im_start|>system\n{instrucao}<|im_end|>\n<|im_start|>user\n{entrada}<|im_end|>\n<|im_start|>assistant\n"

    try:
        inicio = time.time()

        output = llm(
            prompt_final,
            max_tokens=1024,
            stop=["<|im_end|>"],
            temperature=temperatura
        )

        fim = time.time()

        return jsonify({
            "resposta": output["choices"][0]["text"].strip(),
            "stats": {
                "tempo": f"{fim - inicio:.2f}s",
                "modelo": "Qwen-2.5-1.5B",
                "tokens_gerados": len(output["choices"][0]["text"].split()) # Estimativa simples
            }
        })

    except Exception as e:
        return jsonify({"erro": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=PORTA)