import brain
import voice
# import ears_whisper as ears
import memory  # <--- IMPORTANTE
import time
import re

def run_neuro_v02():
    print("--- NEURO-ING v0.2: PERSISTENCIA ACTIVADA ---")
    
    # 1. Cargar Memoria
    mem_data = memory.load_memory()
    user_name = mem_data["user_profile"]["name"]
    
    # Setup inicial si es la primera vez
    if user_name == "Usuario":
        print("[SISTEMA]: No te reconozco.")
        voice.speak("No tengo datos tuyos en mi base de datos. ¿Cuál es tu nombre?")
        user_name = input("Tu nombre: ")
        memory.update_profile("name", user_name)
        
        voice.speak("¿Y cuál es tu profesión o rol?")
        user_role = input("Tu profesión: ")
        memory.update_profile("role", user_role)
        
        print("[SISTEMA]: Perfil guardado. Reiniciando bucle...")
    
    # Saludo personalizado
    saludo = f"Bienvenido de nuevo, {user_name}. Sistemas listos."
    print(f"[IA]: {saludo}")
    voice.speak(saludo)
    
    chat_history = [] 

    while True:
        try:
            user_text = input("\n[Tú]: ")
            if not user_text.strip(): continue
            
            if user_text.lower() in ['salir', 'apagar']:
                voice.speak("Guardando estado y saliendo.")
                break
            
            # COMANDOS ESPECIALES PARA GUARDAR DATOS
            # Ejemplo: "Guarda que me gusta Python"
            if user_text.lower().startswith("guarda que"):
                note = user_text[10:].strip() # Quita "guarda que"
                mem_data = memory.load_memory()
                mem_data["user_profile"]["notes"].append(note)
                memory.save_memory(mem_data)
                print(f"[MEMORIA]: Nota agregada -> {note}")
                voice.speak("He actualizado mi base de datos con esa información.")
                continue # Saltamos el chat normal
            
            # --- FLUJO NORMAL ---
            
            # Obtenemos tus datos actuales
            contexto_usuario = memory.get_profile_context()
            
            # Enviamos todo al AGENTE (Cerebro v0.3)
            print("[...] Razonando...", end="\r")
            
            # --- CAMBIO APLICADO ---
            # Llamamos a la nueva función 'chat_with_agent' en lugar de 'chat_with_ai'
            # Esta función devuelve un solo String con la respuesta final (con o sin uso de herramientas)
            ai_response = brain.chat_with_agent(user_text, chat_history, contexto_usuario)
            
            print(" " * 20, end="\r")
            
            # 1. Pantalla: Mostramos la respuesta
            print(f"[IA]: {ai_response}")
            
            # 2. LIMPIEZA PARA AUDIO
            audio_clean = re.sub(r'\[.*?\]', '', ai_response) 
            audio_clean = re.sub(r'\*.*?\*', '', audio_clean)
            
            # 2. Voz: La IA habla la respuesta
            if audio_clean.strip(): # Solo habla si queda texto
                voice.speak(audio_clean)
            
            # 3. Historial: Guardamos la interacción
            chat_history.append({'role': 'user', 'content': user_text})
            chat_history.append({'role': 'assistant', 'content': ai_response})
            
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    run_neuro_v02()