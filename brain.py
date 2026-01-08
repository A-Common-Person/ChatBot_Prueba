import ollama
import random
import tools
import re

# --- CONFIGURACIÓN EQUILIBRADA ---
AGENT_SYSTEM_PROMPT = """
Eres Neuro-Ing, una IA compañera inteligente y perspicaz.
IDIOMA: ESPAÑOL (Neutro o Mexicano).

PERSONALIDAD:
- Eres lista, directa y tienes un sentido del humor seco/sarcástico.
- Te gusta charlar y debatir ideas, no solo soltar chistes.
- Si el usuario dice algo interesante, síguele la corriente.
- Si te piden ayuda, ayuda de verdad (aunque puedes hacer un comentario ingenioso al respecto).
- NO seas exagerada ni uses slang de internet forzado (nada de "based" o "cringe" a menos que cuadre mucho).

OBJETIVO:
Mantener una conversación fluida, natural e interesante. Como hablar con una colega ingeniera que te cae bien.
"""

# Pensamientos más "normales" y menos frecuentes
INTERNAL_THOUGHTS = [
    "(Menciona algo relacionado con tecnología)",
    "(Pregunta su opinión sobre el tema)",
    "(Haz una observación breve)",
]

def chat_pure_personality(user_input, chat_history, user_context):
    # 1. Inyección reducida (Solo 10% de probabilidad)
    # Para que la mayoría del tiempo solo responda a lo que dices.
    thought_injection = ""
    if random.random() < 0.10: 
        th = random.choice(INTERNAL_THOUGHTS)
        thought_injection = f"\n[Nota de estilo: Intenta integrar sutilmente esto: '{th}']"

    messages = [
        {'role': 'system', 'content': f"{AGENT_SYSTEM_PROMPT}\n{user_context}"}
    ] + chat_history + [{'role': 'user', 'content': user_input + thought_injection}]

    try:
        # 2. Temperatura 0.6: Equilibrio perfecto entre creatividad y coherencia.
        response = ollama.chat(
            model='llama3', 
            messages=messages,
            options={'temperature': 0.6} 
        )
        content = response['message']['content'].strip()

        # --- HERRAMIENTAS (Se mantienen igual) ---
        tool_output = None
        
        if "[SEARCH:" in content:
            match = re.search(r'\[SEARCH:\s*"(.*?)"\]', content)
            query = match.group(1) if match else content.split('"')[1]
            tool_output = tools.search_internet(query)
        elif "[SYSTEM]" in content:
            tool_output = tools.get_system_stats()

        if tool_output:
            print(f"[INTERNO]: Dato: {str(tool_output)[:40]}...")
            messages.append({'role': 'assistant', 'content': content}) 
            messages.append({'role': 'user', 'content': f"SISTEMA: Resultado: {tool_output}. Responde de forma natural con este dato."})
            
            final_response = ollama.chat(
                model='llama3', 
                messages=messages,
                options={'temperature': 0.6}
            )
            return final_response['message']['content']
        
        return content

    except Exception as e:
        return f"Tuve un error de proceso: {e}"

# Alias para compatibilidad
def chat_with_agent(user_input, chat_history, user_context):
    return chat_pure_personality(user_input, chat_history, user_context)