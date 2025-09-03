document.addEventListener('DOMContentLoaded', function() {
    const questionForm = document.getElementById('questionForm');
    const questionInput = document.getElementById('question');
    const responseArea = document.getElementById('responseArea');
    const responseText = document.getElementById('responseText');
    const loadingIndicator = document.getElementById('loadingIndicator');
    const errorArea = document.getElementById('errorArea');
    const errorText = document.getElementById('errorText');
    const exampleQuestions = document.querySelectorAll('.example-question');

    // Ocultar todas las áreas de resultados
    function hideAllResults() {
        responseArea.classList.add('d-none');
        errorArea.classList.add('d-none');
        loadingIndicator.classList.add('d-none');
    }

    // Mostrar el estado de carga
    function showLoading() {
        hideAllResults();
        loadingIndicator.classList.remove('d-none');
    }

    // Mostrar respuesta
    function showResponse(response) {
        hideAllResults();
        responseText.textContent = response;
        responseArea.classList.remove('d-none');
    }

    // Mostrar error
    function showError(error) {
        hideAllResults();
        errorText.textContent = error;
        errorArea.classList.remove('d-none');
    }

    // Gestionar el envío del formulario
    questionForm.addEventListener('entregar', async function(e) {
        e.preventDefault();
        
        const question = questionInput.value.trim();
        if (!question) {
            showError('Por favor ingrese una pregunta');
            return;
        }

        showLoading();

        try {
            const response = await fetch('/api/ask', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ question: question })
            });

            const data = await response.json();

            if (response.ok && data.status === 'success') {
                showResponse(data.response);
            } else {
                showError(data.message || data.error || 'Se produjo un error');
            }
        } catch (error) {
            console.error('Error:', error);
            showError('Error de red. Por favor, revisa tu conexión y vuelve a intentarlo.');
        }
    });

    // Manejar preguntas de ejemplo
    exampleQuestions.forEach(button => {
        button.addEventListener('click', function() {
            questionInput.value = this.textContent;
            questionInput.focus();
        });
    });

    // Centrarse en la entrada cuando se carga la página
    questionInput.focus();

    // Agregue soporte para la tecla Enter para una mejor experiencia de usuario
    questionInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            questionForm.dispatchEvent(new Event('submit'));
        }
    });

    // Probar el estado de la API al cargar la página
    fetch('/api/health')
        .then(response => response.json())
        .then(data => {
            console.log('Comprobación del estado de la API:', data);
        })
        .catch(error => {
            console.warn('Falló la comprobación del estado de la API:', error);
        });
});
