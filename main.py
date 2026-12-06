from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = 'kunci_rahasia_kaskelas'

DAFTAR_SISWA = [
    "Risky", "Hikmal", "Alfian", "Ardi", "Ares", "Bagus", "Berliana", 
    "Danish", "Aldi", "Clara", "Zaki", "Nopal", "Fazry", "Galeh", 
    "Haped", "Isa", "Oliv", "Aska", "Zidan", "Mayliza", "Sandy", 
    "Raffi", "Ajam", "Fitra", "Sanu", "Nizar", "Ima", "Penta", 
    "Radit", "Reza", "Nisa", "Sukma", "Thomas", "Tsani", "Zakina"
]

def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS kas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT,
            bulan TEXT,
            minggu INTEGER,
            status TEXT
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS pengeluaran (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            keterangan TEXT,
            jumlah INTEGER
        )
    ''')
    
    cek_data = conn.execute('SELECT COUNT(*) FROM kas').fetchone()[0]
    if cek_data == 0:
        for nama in DAFTAR_SISWA:
            for minggu in range(1, 5):
                conn.execute('INSERT INTO kas (nama, bulan, minggu, status) VALUES (?, ?, ?, ?)',
                             (nama, 'November', minggu, 'Belum'))
    conn.commit()
    conn.close()

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == 'Zakitkj' and password == '11':
            session['user'] = username
            return redirect(url_for('index'))
        else:
            error = 'Username atau password salah!'
    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/')
def index():
    if 'user' not in session:
        return redirect(url_for('login'))
        
    conn = get_db()
    pilih_bulan = request.args.get('bulan', 'November')
    pilih_minggu = request.args.get('minggu', '1')
    
    data_kas = conn.execute(
        'SELECT * FROM kas WHERE bulan = ? AND minggu = ?', 
        (pilih_bulan, pilih_minggu)
    ).fetchall()
    
    data_keluar = conn.execute('SELECT * FROM pengeluaran').fetchall()
    
    total_lunas = conn.execute("SELECT COUNT(*) FROM kas WHERE status = 'Lunas'").fetchone()[0]
    total_pemasukan = total_lunas * 3000
    
    total_pengeluaran = conn.execute("SELECT SUM(jumlah) FROM pengeluaran").fetchone()[0] or 0
    saldo_akhir = total_pemasukan - total_pengeluaran
    
    conn.close()
    return render_template('index.html', 
                           kas=data_kas, 
                           pengeluaran=data_keluar,
                           bulan_aktif=pilih_bulan, 
                           minggu_aktif=int(pilih_minggu), 
                           pemasukan=total_pemasukan,
                           total_keluar=total_pengeluaran,
                           saldo=saldo_akhir)

@app.route('/ubah/<int:id>', methods=['POST'])
def ubah(id):
    if 'user' not in session:
        return redirect(url_for('login'))
        
    bulan = request.form.get('bulan')
    minggu = request.form.get('minggu')
    
    conn = get_db()
    row = conn.execute('SELECT status FROM kas WHERE id = ?', (id,)).fetchone()
    status_baru = 'Lunas' if row['status'] == 'Belum' else 'Belum'
    conn.execute('UPDATE kas SET status = ? WHERE id = ?', (status_baru, id))
    conn.commit()
    conn.close()
    
    return redirect(url_for('index', bulan=bulan, minggu=minggu))

@app.route('/tambah_pengeluaran', methods=['POST'])
def tambah_pengeluaran():
    if 'user' not in session:
        return redirect(url_for('login'))
        
    keterangan = request.form.get('keterangan')
    jumlah = int(request.form.get('jumlah'))
    
    conn = get_db()
    conn.execute('INSERT INTO pengeluaran (keterangan, jumlah) VALUES (?, ?)', (keterangan, jumlah))
    conn.commit()
    conn.close()
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)