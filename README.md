# Una cosita para ti ♡ — versión final

## Publicación
1. Descomprime el ZIP. Sube el contenido (no el ZIP) a un repositorio de GitHub, incluyendo `.streamlit/config.toml` y `.gitignore`.
2. Abre https://share.streamlit.io/ y crea la aplicación seleccionando tu repositorio, rama `main` y archivo `app.py`.
3. En Advanced settings / Secrets, o Manage app > Settings > Secrets, pega la configuración del archivo de configuración de WhatsApp que te entregaron por separado. No subas ese archivo a GitHub.
4. Despliega y prueba las tres respuestas y un vale desde tu celular antes de compartir.

La destinataria pulsa Enviar dentro de WhatsApp; no se envían mensajes automáticamente. Los vales se desbloquean solamente si elige Sí. Puede guardar una página HTML con sus doce tarjetas, que conserva los enlaces de WhatsApp. El estado de la app es de sesión y puede perderse al recargar; el HTML descargado permite conservar los vales. No hay base de datos ni seguimiento oculto. Si quieres privacidad, restringe el acceso a la app y al repositorio según tu configuración.

Para cambiar el nombre o firma, edita `DE` y `PARA` en app.py. El número se configura únicamente en Secrets. Ejecutar localmente: `pip install -r requirements.txt` y `streamlit run app.py`. Para probar WhatsApp localmente crea `.streamlit/secrets.toml` con la configuración, sin publicarlo.

Actualización: seis pantallas de declaración, incluyendo lo que te cautivó de su personalidad.
