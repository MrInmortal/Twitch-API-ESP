import os
import logging
from datetime import datetime
from collections import defaultdict
from flask import Flask, request, jsonify, render_template
from werkzeug.middleware.proxy_fix import ProxyFix
from ai_service import get_ai_response

# Configurar el registro
logging.basicConfig(level=logging.DEBUG)

# Crear una aplicación Flask
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Limitación simple de la tasa en memoria
rate_limit_storage = defaultdict(list)
RATE_LIMIT_REQUESTS = 10  # Solicitudes por minuto
RATE_LIMIT_WINDOW = 60  # Segundos

def is_rate_limited(identifier):
    """Comprobación de limitación de velocidad simple"""
    now = datetime.now()
    # Limpiar solicitudes antiguas
    rate_limit_storage[identifier] = [
        timestamp for timestamp in rate_limit_storage[identifier] 
        if (now - timestamp).seconds < RATE_LIMIT_WINDOW
    ]
    
    # Verificar si se excedió el límite
    if len(rate_limit_storage[identifier]) >= RATE_LIMIT_REQUESTS:
        return True
    
    # Agregar solicitud actual
    rate_limit_storage[identifier].append(now)
    return False

@app.route('/')
def index():
    """Interfaz de prueba sencilla"""
    return render_template('index.html')

@app.route('/api/ask', methods=['POST', 'GET'])
def ask_question():
    """Punto final de la API principal para las preguntas de Nightbot"""
    try:
        # Obtener la pregunta de la solicitud
        if request.method == 'POST':
            if request.is_json:
                data = request.get_json()
                question = data.get('question', '').strip()
            else:
                question = request.form.get('question', '').strip()
        else:  # Solicitud GET (para compatibilidad con Nightbot)
            question = request.args.get('question', '').strip()
        
        if not question:
            return jsonify({
                'error': 'No question provided',
                'message': 'Please provide a question parameter'
            }), 400
        
        # Limitación de velocidad (utilizar IP como identificador)
        client_ip = request.remote_addr
        if is_rate_limited(client_ip):
            return jsonify({
                'error': 'Rate limit exceeded',
                'message': 'Too many requests. Please wait a moment.'
            }), 429
        
        # Registrar la pregunta entrante
        app.logger.info(f"Question received from {client_ip}: {question}")
        
        # Obtener respuesta de IA
        response = get_ai_response(question)
        
        # Formato de respuesta para Nightbot (respuesta de texto simple)
        result = {
            'response': response,
            'timestamp': datetime.now().isoformat(),
            'status': 'success'
        }
        
        app.logger.info(f"Respuesta enviada: {response[:100]}...")
        return jsonify(result)
        
    except Exception as e:
        app.logger.error(f"Pregunta de error al procesar: {str(e)}")
        return jsonify({
            'error': 'Error Interno del Servidor',
            'message': 'Lo siento, se produjo un error al procesar tu pregunta. Inténtalo de nuevo.',
            'status': 'error'
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'service': 'Nightbot AI API'
    })

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'error': 'Endpoint no encontrado',
        'message': 'El Endpoint solicitado no existe'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'error': 'Error Interno del Servidor',
        'message': 'Se produjo un error inesperado'
    }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
