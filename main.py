from fastapi import FastAPI
from pydantic import BaseModel
from supabase import create_client, Client
import uvicorn

app = FastAPI()

# --- [1. SUPABASE BİLGİLERİN] ---
# Buraya Supabase'den aldığın bilgileri yapıştır:
SUPABASE_URL = "https://cqgnpwimtpfvwcaqzdns.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImNxZ25wd2ltdHBmdndjYXF6ZG5zIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzAyMDE4MTAsImV4cCI6MjA4NTc3NzgxMH0.Ir_v1kn685nWGXcJPdugPeVk7cFWyjkP0Gg73xjclcQ"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# --- [2. ŞEMALAR] ---
class HasatSemasi(BaseModel):
    dikim_id: int
    miktar: float
    kalite: str

class StokSemasi(BaseModel):
    malzeme_adi: str
    miktar: float
    birim: str

# --- [3. BULUT KAPILARI (ENDPOINTS)] ---

@app.get("/hasatlar")
def hasat_getir():
    # Supabase'den hasat tablosundaki tüm verileri çek
    res = supabase.table("hasatlar").select("*").execute()
    return {"hasat_kayitlari": res.data}

@app.post("/hasat-ekle")
def hasat_ekle(hasat: HasatSemasi):
    # Supabase'e yeni hasat ekle
    supabase.table("hasatlar").insert({
        "dikim_id": hasat.dikim_id,
        "miktar": hasat.miktar,
        "kalite": hasat.kalite
    }).execute()
    return {"mesaj": "Buluta kaydedildi!"}

@app.get("/stoklar")
def stok_getir():
    res = supabase.table("stoklar").select("*").execute()
    return {"stok_kayitlari": res.data}

@app.post("/stok-ekle")
def stok_ekle(stok: StokSemasi):
    supabase.table("stoklar").insert({
        "malzeme_adi": stok.malzeme_adi,
        "miktar": stok.miktar,
        "birim": stok.birim
    }).execute()
    return {"mesaj": "Stok buluta uçtu!"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)