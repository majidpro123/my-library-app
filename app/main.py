from flask import Flask, jsonify, request
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)

# --- INISIALISASI METRICS PROMETHEUS ---
metrics = PrometheusMetrics(app)
metrics.info('app_info', 'Application info', version='1.0.3')
# ---------------------------------------

# Data Buku (Simulasi Database)
books = [
    {"id": 1, "title": "DevOps Handbook", "author": "Gene Kim"},
    {"id": 2, "title": "Python Crash Course", "author": "Eric Matthes"},
    {"id": 3, "title": "makananku", "author": "jokowi"}
]

# --- 1. ROUTE ROOT (Health Check) ---
# Ini yang dicari oleh test_health_check
@app.route('/', methods=['GET'])
def home():
    return "Library API is Running!", 200

# --- 2. ROUTE API BOOKS (GET & POST) ---
# Ini yang dicari oleh test_add_book dan get_books
@app.route('/api/books', methods=['GET', 'POST'])
def manage_books():
    if request.method == 'GET':
        return jsonify({"data": books, "count": len(books)})
    
    if request.method == 'POST':
        new_book = request.get_json()
        
        # Validasi input sederhana
        if not new_book or 'title' not in new_book or 'author' not in new_book:
            return jsonify({"error": "Invalid data"}), 400
            
        # Tambah ID otomatis
        new_id = len(books) + 1
        new_book['id'] = new_id
        books.append(new_book)
        
        return jsonify(new_book), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)