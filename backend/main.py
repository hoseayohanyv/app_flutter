from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import sqlite3
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# KONFIGURASI CORS (Penting agar tidak diblokir oleh Browser)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Fungsi koneksi ke file database.db
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Inisialisasi Tabel (Dijalankan otomatis saat server start)
def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# Model Data untuk FastAPI
class Note(BaseModel):
    id: int | None = None
    title: str
    content: str

@app.get("/notes", response_model=List[Note])
async def get_notes():
    conn = get_db_connection()
    notes = conn.execute('SELECT * FROM notes').fetchall()
    conn.close()
    return [dict(note) for note in notes]

@app.post("/notes")
async def create_note(note: Note):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO notes (title, content) VALUES (?, ?)',
        (note.title, note.content)
    )
    conn.commit()
    new_id = cursor.lastrow_id
    conn.close()
    return {"id": new_id, "title": note.title, "content": note.content}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)