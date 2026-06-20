import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer("Вітаю в мому боті")


@dp.message(F.text)
async def sms_replay(message: Message):
    text = message.text.lower()
    if "привіт" in text:
        await message.answer("Здороу")
    elif "бувай" in text:
        await message.answer("гуд бай")
    elif "як справи" in text:
        await message.answer("норм")
    elif "дякую" in text:
        await message.answer("будьласка")
    else:
        await message.answer("Я тебе не зрозумів")

async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())