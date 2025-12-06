import requests
import os

def descargar_zoom_directo(url, nombre_archivo="video_zoom.mp4"):
    """Descarga un archivo directamente desde una URL firmada de Zoom."""
    
    # Intenta obtener el contenido del video
    print(f"Iniciando descarga de: {url}")
    try:
        # Stream=True permite descargar archivos grandes de forma eficiente
        respuesta = requests.get(url, stream=True)
        respuesta.raise_for_status()  # Lanza un error si la solicitud no fue exitosa
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al intentar acceder a la URL: {e}")
        return

    # Escribe el contenido en un archivo
    print(f"Descargando en: {nombre_archivo}")
    try:
        # Especificamos el tamaño total del archivo para el progreso
        total_size = int(respuesta.headers.get('content-length', 0))
        chunk_size = 1024 # 1 KB
        bytes_descargados = 0

        with open(nombre_archivo, 'wb') as f:
            for fragmento in respuesta.iter_content(chunk_size=chunk_size):
                if fragmento: # filtrar fragmentos keep-alive vacíos
                    f.write(fragmento)
                    bytes_descargados += len(fragmento)
                    # Opcional: imprimir el progreso (puedes omitir esta parte)
                    if total_size > 0:
                        progreso = (bytes_descargados / total_size) * 100
                        print(f"Progreso: {progreso:.2f}%", end='\r', flush=True)

        print(f"\n✅ Descarga completada. Archivo guardado como: {nombre_archivo}")
    except Exception as e:
        print(f"❌ Error al guardar el archivo: {e}")

if __name__ == "__main__":
    # La URL que proporcionaste
    zoom_url = "https://ssrweb.zoom.us/replay04/2025/01/10/0E64FDFE-FE2B-4AB0-BF93-AA5515DCCBCD/GMT20250110-083534_Recording.cutfile.20250113201231692_1760x900.mp4?response-content-type=video%2Fmp4&response-cache-control=max-age%3D0%2Cs-maxage%3D86400&data=b2e477d0b452c8b3f5da631fe572c8a4082d1243a523601b357f8630da6126a2&s001=yes&cid=us02&fid=cmJt65EavQIfdbd7DPhQ51HQMPXiEQ-Z2zIlvW4ruX6aDZZ5tBhHlQv5inTGyfKxI81yXBSN-YX5Hk0K.wKk7d-HI-U-nTXNJ&s002=YZbfXGzUpHoYVXLT5PhAySZuHcokPftT1HzdygT0goexCfWWn85xhKh-_-zBDyct9qQn5OU8bMWZAuNnSo24adkrFwyZ.lK7JV-Lwaj18ihBF&tid=v=2.0;clid=us02;rid=WEB_c7be2d1688be143e9fa8b02de6e2e41a&Policy=eyJTdGF0ZW1lbnQiOiBbeyJSZXNvdXJjZSI6Imh0dHBzOi8vc3Nyd2ViLnpvb20udXMvcmVwbGF5MDQvMjAyNS8wMS8xMC8wRTY0RkRGRS1GRTJCLTRBQjAtQkY5My1BQTU1MTVEQ0NCQ0QvR01UMjAyNTAxMTAtMDgzNTM0X1JlY29yZGluZy5jdXRmaWxlLjIwMjUwMTEzMjAxMjMxNjkyXzE3NjB4OTAwLm1wND9yZXNwb25zZS1jb250ZW50LXR5cGU9dmlkZW8lMkZtcDQmcmVzcG9uc2UtY2FjaGUtY29udHJvbD1tYXgtYWdlJTNETSUyQ3MtbWF4YWdlJTNEODY0MDAmZGF0YT1iMmU0NzdkMGI0NTJjOGIzZjVkYTYzMWZlNTcyYzhhNDA4MmQxMjQzYTUyMzYwMWIzNTdmODYzMGRhNjEyNmEyJnMwMDE9eWVzJmNpZD11czAyJmZpZD1jbUp0NjVFYXZRSWZkYmQ3RFBoUTUxSFFNUFhpRVEtWjJ6SWx2VzRydVg2YURaWjV0QmhIbFF2NWluVEd5Zkt4STgxeVhCU04tWVg1SGswSy53S2s3ZC1ISS1VLW5UWE5KJnMwMDI9WVpiZlhHelVwSG9ZVlhMVDVQaEF5U1p1SGNva1BmdFQxSHpkeWdUMGdvZXhDZldXbjg1eGhLaC1fLXpCRHljdDlxUW41T1U4Yk1XWkF1Tm5TbzI0YWRrckZ3eVoubEs3SlYtTHdhajE4aWhCRiZ0aWQ9dj0yLjA7Y2xpZD11czAyO3JpZD1XRUJfYzdiZTJkMTY4OGJlMTQzZTlmYThiMDJkZTZlMmU0MWEiLCJDb25kaXRpb24iOnsiRGF0ZUxlc3NUaGFuIjp7IkFXUzpFcG9jaFRpbWUiOjE3NjQ3OTM1Njh9fX1dfQ__&Signature=TIZX8z2hpguuFIwDjlaawZs7zFUDwzj1B08NtAXJTDZJdt86bOkD2jcn2Y4V4vdu85Uez3iZKP6g-UlZ~VNxZtGAZCH-JMuzmhkDpPl01wzyGiYaTxCqmujtQwTDufEyw0lyAulGG2XIQ6D~iz80bhCvHpib0rRdeFqVaUfBNmF1caUDgm4Hz5YlxNHMVKl0D6ZQ0ULP~~W6L8cf0Fa-pN4VHsOvqGKBsPdy2sNZWfFB6XBp7wRWbxntbvVJj7cUiD1Veaedc6Q-dsyaw55F4QUDtRfWC4U0pe3SSeKQD1h2N9aWJsl0VIH82pgzblAmudCOJgtET3619f5XzDCNdA__&Key-Pair-Id=K1YYCGW8V4AHXW"
    
    # Puedes extraer el nombre del archivo de la URL para un nombre más limpio si lo deseas
    nombre_sugerido = zoom_url.split('/')[-1].split('?')[0] 
    
    descargar_zoom_directo(zoom_url, nombre_sugerido)