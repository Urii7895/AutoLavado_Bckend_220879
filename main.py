from fastapi import FastAPI

app = FastAPI(title="AutoLavado API", description="API para firmas y autolavado", version="1.0.0")

@app.get("/")
def read_root():
    return {"message": "¡Tu API funciona, loko!"}

@app.get("/firma/{cliente}")
def firmar(cliente: str):
    return {"cliente": cliente, "firma": "✅ firmada"}
