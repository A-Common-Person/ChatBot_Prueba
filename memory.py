import json
import os

MEMORY_FILE = "neuro_memory.json"

# Estructura por defecto si no existe el archivo
DEFAULT_MEMORY = {
    "user_profile": {
        "name": "Usuario",
        "role": "Desconocido",
        "notes": []  # Aquí guardaremos cosas como "Le gusta el anime"
    },
    "conversation_log": []
}

def load_memory():
    """Carga la memoria desde el JSON. Si no existe, crea una nueva."""
    if not os.path.exists(MEMORY_FILE):
        save_memory(DEFAULT_MEMORY)
        return DEFAULT_MEMORY
    
    try:
        with open(MEMORY_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"[!] Error cargando memoria: {e}")
        return DEFAULT_MEMORY

def save_memory(data):
    """Guarda los datos en el JSON."""
    with open(MEMORY_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def update_profile(key, value):
    """Actualiza un campo específico del perfil del usuario."""
    data = load_memory()
    data["user_profile"][key] = value
    save_memory(data)
    print(f"[Memoria] Perfil actualizado: {key} -> {value}")

def get_profile_context():
    """
    Genera un string de resumen para inyectar en el System Prompt.
    Esto es lo que la IA 'lee' sobre ti antes de responder.
    """
    data = load_memory()
    profile = data["user_profile"]
    
    context_str = f"""
    [DATOS DEL USUARIO]
    Nombre: {profile.get('name', 'Usuario')}
    Profesión: {profile.get('role', 'Desconocido')}
    Notas adicionales: {', '.join(profile.get('notes', []))}
    """
    return context_str