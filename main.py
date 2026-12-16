
import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="⭐ Купить Premium"),
            KeyboardButton(text="💬 Поддержка")
        ],
        [
            KeyboardButton(text="👤 Мой профиль"),
            KeyboardButton(text="ℹ️ О приложении")
        ]
    ],
    resize_keyboard=True
)


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "💗 Добро пожаловать в MoneyFlow!\n\n"
        "Выбери нужное действие ниже 👇",
        reply_markup=keyboard
    )


@dp.message(Command("buy"))
@dp.message(F.text == "⭐ Купить Premium")
async def buy(message: Message):
    await message.answer(
        "⭐ MoneyFlow Premium\n\n"
        "Здесь скоро появится оплата через Telegram Stars 💗"
    )


@dp.message(Command("support"))
@dp.message(F.text == "💬 Поддержка")
async def support(message: Message):
    await message.answer(
        "💬 Поддержка MoneyFlow\n\n"
        "Опиши свою проблему одним сообщением\n"
        "Связь с оператором подключим следующим шагом"
    )


@dp.message(Command("profile"))
@dp.message(F.text == "👤 Мой профиль")
async def profile(message: Message):
    await message.answer(
        f"👤 Твой профиль\n\n"
        f"Имя: {message.from_user.first_name}\n"
        f"Telegram ID: {message.from_user.id}\n"
        f"Premium: пока не подключён"
    )


@dp.message(Command("about"))
@dp.message(F.text == "ℹ️ О приложении")
async def about(message: Message):
    await message.answer(
        "💗 MoneyFlow — приложение для управления финансами\n\n"
        "Записывай доходы и расходы, следи за статистикой "
        "и достигай финансовых целей!"
    )


async def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
