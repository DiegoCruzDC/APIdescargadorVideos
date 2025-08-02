from flask import Flask, request, jsonify
from downloader import extraer_link_directo

app = Flask(__name__)

@app.route('/descargar', methods=['POST'])
def descargar():
    data = request.get_json()
    url = data.get('url')

    if not url:
        return jsonify({"error": "No se proporcionó la URL"}), 400

    try:
        resultado = extraer_link_directo(url)
        return jsonify({"mensaje": "Link obtenido", "data": resultado})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
