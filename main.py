from fastapi import FastAPI
from src.utils import logger

app = FastAPI()


async def startup_event():
    logger.info("Starting up the application...")


@app.get("/")
async def root():
    await startup_event()
    return {"message": "Hello World"}