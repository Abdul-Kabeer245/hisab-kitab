from fastapi import FastAPI
from routers.user import router as user_router
from routers.account import router as account_router


app = FastAPI()

app.include_router(user_router)
app.include_router(account_router)

@app.get("/health", tags = ["health"], summary = "liveness probe", description = "Check if the API is running")
def health_check():
    return {"status": "ok"}