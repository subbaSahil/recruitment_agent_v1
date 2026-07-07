from fastapi import FastAPI

app = FastAPI(
    title="Recruitment Agent API",
    version="1.0.0",
)

@app.get("/")
def root():
    return {"message": "Recruitment Agent API is running"}