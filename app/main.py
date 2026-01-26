from flask import Flask, jsonify, request
# --- TAMBAHAN PROMETHEUS ---
from prometheus_flask_exporter import PrometheusMetrics
# ---------------------------

app = Flask(__name__)

# --- INISIALISASI METRICS ---
metrics = PrometheusMetrics(app)
metrics.info('app_info', 'Application info', version='1.0.3')
# ----------------------------

# Data Buku (Simulasi Database)
books = [
    {"id": 1, "title": "DevOps Handbook", "author": "Gene Kim"},
    {"id": 2, "title": "Python Crash Course", "author": "Eric Matthes"},
    {"id": 3, "title": "makananku", "author": "jokowi"}
]

@app.route('/api/books', methods=['GET'])
def get_books():
    return jsonify({"data": books, "count": len(books)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)