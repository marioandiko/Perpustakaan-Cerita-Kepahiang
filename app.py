from flask import Flask, render_template, abort, request
from books import DATA_BUKU  # Mengambil 46 buku dari file books.py

app = Flask(__name__)

@app.route('/')
def index():
    query = request.args.get('search', '').lower()
    if query:
        buku_tersaring = {
            id: detail for id, detail in DATA_BUKU.items()
            if query in detail['judul'].lower() or query in detail['penulis'].lower() or query in detail['deskripsi'].lower()
        }
    else:
        buku_tersaring = DATA_BUKU

    return render_template('index.html', buku_list=buku_tersaring, keyword=request.args.get('search', ''))

@app.route('/baca/<int:book_id>')
def baca(book_id):
    from books import DATA_BUKU
    buku = DATA_BUKU.get(book_id)
    if not buku:
        return "Cerita tidak ditemukan", 404
    return render_template('baca.html', buku=buku)
    
# Halaman Game Edukasi Literasi
@app.route('/game')
def game():
    return render_template('game.html')

if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
