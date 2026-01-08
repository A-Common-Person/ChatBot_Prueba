import psutil
from duckduckgo_search import DDGS

def get_system_stats():
    """Devuelve el estado actual del PC (CPU y RAM)"""
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    return f"CPU Uso: {cpu}% | RAM Uso: {ram}%"

def search_internet(query):
    """Realiza una búsqueda rápida en DuckDuckGo y devuelve un resumen"""
    print(f"[TOOLS]: Buscando en la web: '{query}'...")
    try:
        results = DDGS().text(query, max_results=3)
        if not results:
            return "No encontré resultados relevantes."
        
        summary = ""
        for res in results:
            summary += f"- {res['title']}: {res['body']}\n"
        return summary
    except Exception as e:
        return f"Error en la búsqueda: {e}"

# Diccionario de funciones disponibles para el Cerebro
AVAILABLE_TOOLS = {
    "SYSTEM_STATS": get_system_stats,
    "SEARCH": search_internet
}