from llama_cpp import Llama
import json

# Carrega o modelo na RAM (Otimizado para CPU)
# n_ctx=2048 dá mais margem para textos longos
llm = Llama(
    model_path="qwen2.5-1.5b-instruct-q4_k_m.gguf",
    n_ctx=2048,
    n_threads=2, 
    verbose=False
)

def processar_informacao(instrucao, entrada):
    # Formatação ChatML genérica para o Qwen
    prompt = f"""<|im_start|>system
{instrucao}<|im_end|>
<|im_start|>user
{entrada}<|im_end|>
<|im_start|>assistant
"""

    # Executa a inferência
    output = llm(
        prompt,
        max_tokens=500,
        stop=["<|im_end|>"],
        temperature=0.1
    )

    return output["choices"][0]["text"].strip()

# --- ÁREA DE TESTE (PLAYGROUND) ---
print("\n=== TESTANDO PROCESSAMENTO DE DADOS ACADÊMICOS ===")

# Exemplo genérico: Processamento de uma turma escolar
comando = "Você é um assistente administrativo escolar. Extraia os nomes dos alunos e calcule a estatística de gênero em um JSON com as chaves: 'alunos', 'total_masculino', 'total_feminino', 'percentagem_masculino'."

texto_exemplo = "Na aula de hoje estiveram presentes o Marcos, a Julia, o Roberto, o Lucas e a Beatriz."

resultado = processar_informacao(comando, texto_exemplo)

print("\nEntrada:", texto_exemplo)
print("\nResultado JSON:")
print(resultado)