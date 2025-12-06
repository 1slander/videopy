import yt_dlp

def descargar_zoom_con_contrasena(url_pagina, contrasena):
    """
    Descarga la grabación de Zoom desde la página de reproducción 
    usando la contraseña.
    """
    opciones = {
        'outtmpl': 'videos/%(title)s.%(ext)s',
        'format': 'best',
        # Opción clave para la contraseña de la página de reproducción
        'videopassword': contrasena 
    }

    try:
        with yt_dlp.YoutubeDL(opciones) as ydl:
            print(f"Intentando descargar desde: {url_pagina} con la contraseña proporcionada.")
            ydl.download([url_pagina])
        print("✅ Descarga completada.")
    except Exception as e:
        print(f"❌ Error al descargar con yt-dlp. Es posible que la contraseña o la URL sean incorrectas, o que Zoom haya cambiado sus medidas de seguridad. Error: {e}")

if __name__ == "__main__":
    url_pagina_zoom = input("➡️ Ingresa la URL de la PÁGINA de reproducción de Zoom: ")
    contrasena_zoom = input("🔑 Ingresa la contraseña del video: ")
    descargar_zoom_con_contrasena(url_pagina_zoom, contrasena_zoom)