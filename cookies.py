import yt_dlp
import os

def descargar_zoom_con_cookies(url_pagina, archivo_cookies='cookies.txt'):
    """
    Descarga la grabación de Zoom usando un archivo de cookies para autenticación.
    """
    
    if not os.path.exists(archivo_cookies):
        print(f"❌ Error: El archivo de cookies '{archivo_cookies}' no se encontró.")
        print("Asegúrate de haberlo exportado desde Brave y guardado en la carpeta correcta.")
        return

    opciones = {
        'outtmpl': 'videos/%(title)s.%(ext)s', 
        'format': 'best',
        # ¡yt-dlp usará este archivo para simular la sesión autenticada!
        'cookiefile': archivo_cookies 
    }

    try:
        with yt_dlp.YoutubeDL(opciones) as ydl:
            print(f"Intentando descargar desde: {url_pagina} usando el archivo de cookies.")
            ydl.download([url_pagina])
        print("✅ Descarga completada.")
    except Exception as e:
        print(f"❌ Error al descargar con yt-dlp: {e}")
        print("El extractor de Zoom puede estar fallando. Asegúrate de que las cookies no hayan caducado.")


if __name__ == "__main__":
    # La URL debe ser la de la PÁGINA de reproducción (ej. https://us02web.zoom.us/rec/share/...)
    url_pagina_zoom = input("➡️ Ingresa la URL de la PÁGINA de reproducción de Zoom: ")
    descargar_zoom_con_cookies(url_pagina_zoom)