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

@app.route('/buku/<buku_id>')
def baca_buku(buku_id):
    # Mengubah buku_id menjadi string murni & integer sebagai cadangan pencarian
    buku = DATA_BUKU.get(str(buku_id)) or DATA_BUKU.get(int(buku_id) if str(buku_id).isdigit() else buku_id)
    
    if buku:
        return render_template('baca.html', buku=buku)
    else:
        return abort(404, description="Buku tidak ditemukan")
    
# Halaman Game Edukasi Literasi
@app.route('/game')
def game():
    return render_template('game.html')

if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
