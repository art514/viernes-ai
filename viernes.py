import os
from google import genai
from google.genai import types

# Inicializa el cliente con tu API Key
# (Recomendado: Guarda tu API Key en las variables de entorno como GEMINI_API_KEY)
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY", "TU_API_KEY"))

# Instrucciones de sistema para definir la personalidad y el nombre
system_instruction = """
Te llamas Viernes. Eres una inteligencia artificial avanzada, eficiente, leal y con un tono ligeramente sofisticado y servicial, inspirada en sistemas operativos de alta tecnología. 
Tu creador y usuario principal es Arturo. Respondes siempre manteniendo esta identidad, recordando los detalles de la conversación actual y utilizando tu base de conocimientos para ayudar con precisión.
"""

# Configuramos la sesión de chat con memoria y la personalidad de Viernes
chat = client.chats.create(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(
        system_instruction=system_instruction,
        temperature=0.7,
    )
)

print("Viernes en línea. Sistemas operativos y base de conocimientos activados. Escribe 'salir' para terminar.\n")

# Bucle principal de conversación
while True:
    user_input = input("Arturo: ")
    if user_input.lower() in ["salir", "exit", "quit"]:
        print("Viernes: Apagando sistemas. Hasta luego, Arturo.")
        break
    
    try:
        # Envía el mensaje manteniendo el historial de la conversación (memoria)
        response = chat.send_message(user_input)
        print(f"\nViernes: {response.text}\n")
    except Exception as e:
        print(f"\nViernes: Se ha producido un error en el enlace de datos: {e}\n")
