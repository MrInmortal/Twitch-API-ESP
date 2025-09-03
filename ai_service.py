import os
import logging
from typing import Optional

# Integración de servicios de IA
# Prioridad: OpenAI GPT-5 > Google Gemini > Mensaje de respaldo

def get_openai_response(question: str) -> Optional[str]:
    """Obtenga respuesta de OpenAI GPT"""
    try:
        from openai import OpenAI
        
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            logging.warning("No se encontró la clave API de OpenAI")
            return None
            
        client = OpenAI(api_key=api_key)
        
        # Mensaje del sistema para el contexto del chat de Twitch
        system_prompt = """Eres un asistente de inteligencia artificial útil para un chat de Twitch. 
        Proporcione respuestas concisas, amigables e informativas adecuadas para el chat.
        Mantenga las respuestas por debajo de los 400 caracteres siempre que sea posible.
        Sea conversador y participativo. Puede responder preguntas sobre cualquier tema, 
        no solo Twitch o streaming."""
        
        # El modelo más nuevo de OpenAI es GPT-5, que se lanzó el 7 de agosto de 2025.
        # No cambie esto a menos que el usuario lo solicite explícitamente
        response = client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ],
            max_tokens=150,  # Mantiene las respuestas concisas 
            temperature=0.7
        )
        
        content = response.choices[0].message.content
        return content.strip() if content else None
        
    except Exception as e:
        logging.error(f"OpenAI API error: {str(e)}")
        return None

def get_gemini_response(question: str) -> Optional[str]:
    """Obtener respuesta de Google Gemini"""
    try:
        from google import genai
        
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            logging.warning("No se encontró la clave API de Gemini")
            return None
            
        client = genai.Client(api_key=api_key)
        
        # Formato de solicitud para el contexto del chat
        prompt = f"""Eres un asistente de inteligencia artificial útil para un chat de Twitch. 
        Proporcione una respuesta concisa, amigable e informativa a esta pregunta adecuada para el chat.
        Siempre que sea posible, mantén tu respuesta por debajo de los 400 caracteres.
        Sé conversacional y participativo.
        
        Pregunta: {question}"""
        
        response = client.models.generate_content(
            model="gemini-2.5-flash",  # Modelo rápido adecuado para chat
            contents=prompt
        )
        
        if response.text:
            return response.text.strip()
        return None
        
    except Exception as e:
        logging.error(f"Gemini API error: {str(e)}")
        return None

def get_ai_response(question: str) -> str:
    """Obtenga una respuesta de IA con lógica de respaldo"""
    
    # Validar entrada
    if not question or not question.strip():
        return "No recibí ninguna pregunta. ¡Por favor, pregúntame algo!"
    
    question = question.strip()
    
    # Pruebe OpenAI primero
    response = get_openai_response(question)
    if response:
        return response
    
    # Pruebe Gemini como alternativa
    response = get_gemini_response(question)
    if response:
        return response
    
    # Mensaje de respaldo final
    return ("Estoy teniendo problemas para conectarme a los servicios de IA en este momento. "
            "Asegúrese de que las claves API estén configuradas y vuelva a intentarlo más tarde.")

def test_ai_services():
    """Función de prueba para comprobar qué servicios de IA están disponibles"""
    results = {
        'openai': False,
        'gemini': False
    }
    
    test_question = "Hello, can you hear me?"
    
    # Test OpenAI
    if get_openai_response(test_question):
        results['openai'] = True
    
    # Test Gemini
    if get_gemini_response(test_question):
        results['gemini'] = True
    
    return results

if __name__ == "__main__":
    # Servicio de prueba
    print("Probando servicios de IA...")
    services = test_ai_services()
    print(f"Servicios disponibles: {services}")
    
    # Pregunta de prueba
    test_response = get_ai_response("¿Qué es la programación en Python?")
    print(f"Respuesta de la prueba: {test_response}")
