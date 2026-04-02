from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from aiogram import Bot, Dispatcher, types
from fastapi.middleware.cors import CORSMiddleware
import asyncio

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class Config(BaseModel):
    token: str
    welcome: str

async def bot_worker(token, msg):
    bot = Bot(token=token)
    dp = Dispatcher()
    @dp.message()
    async def h(m: types.Message):
        if m.text == "/start": await m.answer(msg)
    await dp.start_polling(bot)

@app.post("/run")
async def run(c: Config, bt: BackgroundTasks):
    bt.add_task(bot_worker, c.token, c.welcome)
    return {"ok": True}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
