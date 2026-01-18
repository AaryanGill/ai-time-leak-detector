from fastapi import FastAPI

app = FastAPI(title="AI Time Leak Detector")

@app.get("/")
def root():
    return {"message": "Backend running successfully 🚀"}
