import yt_dlp

def extraer_link_directo(url):
    ydl_opts = {
        'format': 'best',
        'quiet': True,
        'noplaylist': True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return {
            "titulo": info.get("title"),
            "url_directa": info.get("url")
        }
