from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello from FastAPI behind Nginx on AWS EC2!"}

@app.get("/health")
def health():
    return {"status": "ok"}
