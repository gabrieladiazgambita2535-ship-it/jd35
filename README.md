JD35 Sports Store - Proyecto entrega (Final)
===========================================

Instrucciones rápidas:

1. Crear y activar un virtualenv (recomendado).
   python -m venv venv
   source venv/bin/activate   (Windows: venv\Scripts\activate)

2. Instalar dependencias:
   pip install -r requirements.txt

3. Ejecutar la aplicación:
   python app.py

4. Abrir en el navegador:
   http://127.0.0.1:5000/  -> Landing page, luego clic en "Entrar a la Tienda"

Notas:
- Las imágenes de producto ya están incluidas en static/img.
- El carrito es simulado usando sesiones de Flask y se borra al terminar la sesión.
- Cambia app.secret_key en app.py para producción.