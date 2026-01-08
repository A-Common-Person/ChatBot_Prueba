import edge_tts
import pygame
import asyncio
import os

# CONFIGURACIÓN
# Voz sugerida: 'es-MX-DaliaNeural' (Español México, voz femenina clara)
VOICE = "es-MX-DaliaNeural"
OUTPUT_FILE = "speech.mp3"

async def generate_audio(text):
    """Genera el archivo de audio desde texto usando Edge-TTS"""
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(OUTPUT_FILE)

def speak(text):
    """
    Función pública para:
    1. Generar audio.
    2. Reproducirlo inmediatamente.
    3. Bloquear el código hasta que termine de hablar (para que no se interrumpa sola).
    """
    try:
        # 1. Generar el archivo de audio (Ejecutar función async de forma síncrona)
        asyncio.run(generate_audio(text))
        
        # 2. Inicializar mixer de Pygame
        pygame.mixer.init()
        pygame.mixer.music.load(OUTPUT_FILE)
        
        # 3. Reproducir
        print(f"🔊 Hablando: {text}") # Debug visual
        pygame.mixer.music.play()
        
        # 4. Esperar a que termine
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            
        # 5. Limpiar (descargar el archivo para poder sobrescribirlo luego)
        pygame.mixer.quit()
        # Opcional: os.remove(OUTPUT_FILE) 

    except Exception as e:
        print(f"Error en módulo de voz: {e}")

# BLOQUE DE PRUEBA
if __name__ == "__main__":
    print("--- Probando Módulo de Voz ---")
    speak("Hola Erik, mis sistemas de audio están operativos al cien por ciento.")