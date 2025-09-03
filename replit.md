# Nightbot AI API
## Descripción general
Esta es una API web basada en Flask diseñada para proporcionar respuestas impulsadas por IA para la integración con el chat de Twitch mediante Nightbot. El servicio implementa un sistema de respaldo que prioriza OpenAI GPT-5, luego Google Gemini, con el manejo de errores adecuado. Incluye limitación de peticiones para evitar abusos y cuenta con una interfaz web simple para probar la funcionalidad de la API.
## Preferencias del usuario
Estilo de comunicación preferido: lenguaje simple y cotidiano.
## Arquitectura del sistema
### Framework Backend
- **API REST basada en Flask** con un único endpoint principal /api/ask que acepta solicitudes GET y POST
- **Capa de servicio de IA modular** (ai_service.py) que abstrae la lógica de los proveedores de IA de la aplicación principal
- **Limitación de peticiones en memoria** usando diccionarios de Python para rastrear marcas de tiempo por identificador
- **Configuración basada en entorno** para claves de API y secretos de sesión
### Estrategia de integración de IA
- **Sistema jerárquico de respaldo**: OpenAI GPT-5 → Google Gemini → Mensaje de respaldo por defecto
- **Respuestas optimizadas para Twitch**: Prompts configurados para contexto de chat con límite de 400 caracteres
- **Manejo de errores**: degradación controlada cuando los servicios de IA no estén disponibles
- **Optimización de respuestas**: máximo de 150 tokens para mantener las respuestas concisas en el chat
## Arquitectura Frontend
- **UI responsiva basada en Bootstrap** con tema oscuro para pruebas
- **JavaScript puro (Vanilla JS)** para manejo de formularios y comunicación con la API
- **Retroalimentación en tiempo real**: estados de carga, manejo de errores y visualización de respuestas
- **Preguntas de ejemplo**: preguntas predefinidas para facilitar las pruebas
Manejo de solicitudes
- **Soporte multi-formato**: análisis de solicitudes JSON y form-data
- **Limitación de peticiones**: 10 solicitudes por minuto por identificador para prevenir spam
- **Compatibilidad con proxy**: middleware ProxyFix para manejo correcto detrás de proxies inversos
## Dependencias externas
### Servicios de IA
- **OpenAI API**: proveedor principal de IA usando el modelo GPT-5 con endpoint de chat completions
- **Google Gemini**: proveedor secundario de IA como opción de respaldo
- **Autenticación**: variables de entorno para OPENAI_API_KEY y GEMINI_API_KEY
### Librerías Frontend
- **Bootstrap 5**: framework CSS con variante de tema oscuro
- **Font Awesome 6.4.0**: librería de íconos para la UI
- **Entrega vía CDN**: hosting externo para recursos CSS e íconos
### Dependencias de Python
- **Flask**: framework web para endpoints de la API y archivos estáticos
- **Werkzeug**: utilidades WSGI incluyendo el middleware ProxyFix
- **OpenAI Python SDK**: cliente oficial para integración con la API de OpenAI
- **Google GenAI**: cliente en Python para acceder a la API de Google Gemini
### Requisitos de infraestructura
- **Variables de entorno**: necesarias para claves de API y gestión de sesiones
- **Servicio de archivos estáticos**: Flask maneja CSS, JavaScript y plantillas
- **Compatibilidad WSGI**: listo para despliegue en múltiples plataformas de hosting

