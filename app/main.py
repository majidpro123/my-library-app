from flask import Flask, jsonify, request, render_template # <-- Tambah render_template
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)

# --- INISIALISASI METRICS PROMETHEUS ---
metrics = PrometheusMetrics(app)
metrics.info('app_info', 'Application info', version='1.0.3')
# ---------------------------------------

# Data Buku (Simulasi Database)
books = [
    {"id": 1, "title": "DevOps", "author": "Riski"},
    {"id": 2, "title": "CI/CD", "author": "Adrian"},
    {"id": 3, "title": "Bal-balan", "author": "Majid"},
    {"id": 4, "title": "Bakso Solo", "author": "Jokoewi"},
    {"id": 5, "title": "Bakso malang", "author": "Jono"}
]

# --- 1. ROUTE ROOT (Tampilkan HTML Tabel) ---
@app.route('/', methods=['GET'])
def home():
    # Mengirim data 'books' ke dalam file 'index.html'
    return render_template('index.html', books=books)

# --- 2. ROUTE API BOOKS (Tetap JSON untuk sistem lain) ---
@app.route('/api/books', methods=['GET', 'POST'])
def manage_books():
    if request.method == 'GET':
        return jsonify({"data": books, "count": len(books)})
    
    if request.method == 'POST':
        new_book = request.get_json()
        if not new_book or 'title' not in new_book or 'author' not in new_book:
            return jsonify({"error": "Invalid data"}), 400
            
        new_id = len(books) + 1
        new_book['id'] = new_id
        books.append(new_book)
        return jsonify(new_book), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)