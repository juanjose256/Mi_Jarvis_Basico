import speech_recognition as sr
import pyttsx3
import datetime

# Configurar la voz (Text-to-Speech)
engine = pyttsx3.init()
voces = engine.getProperty('voices')
# Intenta usar la voz en español si está disponible, sino usa la por defecto
engine.setProperty('voice', voces[0].id) 

def hablar(texto):
    engine.say(texto)
    engine.runAndWait()

def escuchar():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Escuchando...")
        # Ajusta el ruido de fondo
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

        try:
            print("Reconociendo...")
            comando = recognizer.recognize_google(audio, language='es-MX')
            print(f"Tú dijiste: {comando}")
            return comando.lower()
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            print("Error al conectarse a Google.")
            return ""

# Función principal
def iniciar_jarvis():
    hablar("Iniciando sistemas. Hola, soy Jarvis. ¿En qué te puedo ayudar?")
    
    while True:
        comando = escuchar()
        
        if 'hola' in comando:
            hablar("Hola señor, espero que esté teniendo un excelente día.")
            
        elif 'hora' in comando:
            hora_actual = datetime.datetime.now().strftime('%I:%M %p')
            hablar(f"Señor, la hora actual es {hora_actual}")
            
        elif 'apagar' in comando or 'salir' in comando:
            hablar("Apagando sistemas. Hasta luego.")
            break

if __name__ == "__main__":
    iniciar_jarvis()
