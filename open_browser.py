from fastapi import FastAPI
import sqlite3

app=FastAPI(title="Jarvis Dashboard")

@app.get("/memory")
def memory():
    conn=sqlite3.connect('../memory/memory.db')
    c=conn.cursor()
    rows=c.execute('SELECT text FROM history ORDER BY rowid DESC LIMIT 20').fetchall()
    conn.close()
    return {"history":[r[0] for r in rows]}
