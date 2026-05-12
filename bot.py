import asyncio
import aiohttp
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = os.getenv("TELEGRAM_TOKEN")
API_KEY = os.getenv("MOONSHOT_API_KEY")
API_URL = "https://api.moonshot.cn/v1/chat/completions"

bot = Bot(token=TOKEN)
dp = Dispatcher()

async def ask_ai(text):
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    data = {"model": "moonshot-v1-8k", "messages": [{"role": "user", "content": text}]}
    async with aiohttp.ClientSession() as session:
        async with session.post(API_URL, headers=headers, json=data) as r:
            result = await r.json()
            return result["choices"][0]["message"]["content"]

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("🤖 جاهز!")

@dp.message()
async def chat(message: types.Message):
    await message.answer("⏳...")
    response = await ask_ai(message.text)
    await message.answer(response)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())