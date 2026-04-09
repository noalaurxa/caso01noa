from flask import Flask, request, send_file
import yt_dlp
import os
import glob

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head>
        <title>Descargador Pro</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
    </head>
    <body style="font-family: sans-serif; text-align:center; padding:50px; background:#f0f2f5;">
        <div style="background:white; padding:30px; border-radius:15px; display:inline-block; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
            <h1 style="color:#028090;">🚀 Descargador Multimedia</h1>
            <p style="color:#555;">YouTube, TikTok, Instagram y más</p>
            <form action="/download" method="get">
                <input type="text" name="url" placeholder="Pega el link aquí..." 
                       style="width:300px; padding:12px; border:1px solid #ddd; border-radius:5px;">
                <br><br>
                <button type="submit" style="padding:12px 25px; background:#028090; color:white; border:none; border-radius:5px; cursor:pointer; font-weight:bold;">
                    DESCARGAR AHORA
                </button>
            </form>
            <p style="font-size:11px; color:#888; margin-top:20px;">Servidor AWS EC2 - Docker v1.0</p>
        </div>
    </body>
    </html>
    """

@app.route('/download')
def download():
    url = request.args.get('url')
    if not url:
        return "Falta la URL", 400

    # Usamos la carpeta /tmp porque tiene permisos de escritura garantizados
    output_path = '/tmp/video_final.mp4'

    # Borrar versiones anteriores para evitar errores de duplicado
    if os.path.exists(output_path):
        try: os.remove(output_path)
        except: pass

    # Configuracion para intentar evadir bloqueos
    ydl_opts = {
        'format': 'best',
        'outtmpl': output_path,
        'noplaylist': True,
        'no_check_certificate': True,
        'quiet': False,
        # Simulamos ser un navegador común
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36'
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        # Verificamos que el archivo realmente se descargo
        if os.path.exists(output_path):
            return send_file(output_path, as_attachment=True)
        else:
            return "Error: El archivo no se pudo crear en el servidor.", 500
            
    except Exception as e:
        # Si YouTube bloquea, este mensaje te dira por que
        return f"Error en el servidor: {str(e)}", 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
