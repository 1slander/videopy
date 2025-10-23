import yt_dlp

def descargar_video(url):
    opciones = {
        'outtmpl': 'videos/%(title)s.%(ext)s',  # Guarda el video en la carpeta "videos"
        'format': 'best'  # Descarga la mejor calidad disponible
    }

    with yt_dlp.YoutubeDL(opciones) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    url = input("Ingresa la URL del video de Wistia: ")
    descargar_video(url)
    print("Descarga completada.")