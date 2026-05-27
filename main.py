from fastapi import FastAPI, HTTPException
import mysql.connector
from dotenv import load_dotenv
import os

# load env
load_dotenv()

app = FastAPI()

# koneksi database
def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

# root test
@app.get("/")
def read_root():
    return {"message": "Kas RW API berjalan"}

# GET semua transaksi
@app.get("/transaksi")
def get_transaksi():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM transaksi")
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result

# POST tambah transaksi
@app.post("/transaksi")
def tambah_transaksi(tanggal: str, keterangan: str, jenis: str, jumlah: float):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO transaksi (tanggal, keterangan, jenis, jumlah)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(query, (tanggal, keterangan, jenis, jumlah))
    conn.commit()

    cursor.close()
    conn.close()

    return {"message": "Transaksi berhasil ditambahkan"}