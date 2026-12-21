import os
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.utils.keyboard import InlineKeyboardBuilder

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = "https://wishlist-mauve-beta.vercel.app"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(
        text="🎁 Открыть виш-лист",
        web_app=WebAppInfo(url=WEBAPP_URL)
    ))
    await message.answer(
        "Привет! 👋\n\nЭто твой личный виш-лист для подарков. "
        "Нажми кнопку ниже, чтобы добавить желания или посмотреть список.",
        reply_markup=kb.as_markup()
    )

@dp.message(lambda m: m.web_app_data)
async def webapp_data(message: types.Message):
    data = message.web_app_data.data
    await message.answer(f"📋 Твой список:\n\n{data[:3500]}")

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())