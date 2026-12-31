from fastapi import FastAPI

app = FastAPI()

@app.get("/hello")
def hello(naam: str = "दोस्त"):
    return {"message": "नमस्ते " + naam}
