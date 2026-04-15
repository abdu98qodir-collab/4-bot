import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8631386176:AAGZ0OpS21IuoM2VJU_uUYyOnHjWkpq_56g"

dp = Dispatcher()

def main_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="1-mehmonxona"), KeyboardButton(text="2-mehmonxona")],
            [KeyboardButton(text="3-mehmonxona"), KeyboardButton(text="4-mehmonxona")],
            [KeyboardButton(text="5-mehmonxona"), KeyboardButton(text="6-mehmonxona")],
            [KeyboardButton(text="7-mehmonxona"), KeyboardButton(text="8-mehmonxona")]
        ],
        resize_keyboard=True
    )
    return keyboard

@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(
        f"Salom, {html.bold(message.from_user.full_name)}!\nMehmonxonani tanlang:",
        reply_markup=main_keyboard()
    )

@dp.message(Command("yordam"))
async def yordam_handler(message: Message):
    await message.answer("Pastdagi tugmalardan birini bosing.")

@dp.message()
async def hotel_handler(message: Message):
    text = message.text

    if text == "1-mehmonxona":
        await message.answer(
            "🏨 Hilton Hotel\n"
            "📍 Toshkent\n"
            "💰 Narxi: 500 000 so'm\n"
            "📞 Tel: +998 90 111 11 11"
        )

    elif text == "2-mehmonxona":
        await message.answer(
            "🏨 Grand Plaza\n"
            "📍 Samarqand\n"
            "💰 Narxi: 420 000 so'm\n"
            "📞 Tel: +998 90 222 22 22"
        )

    elif text == "3-mehmonxona":
        await message.answer(
            "🏨 City Hotel\n"
            "📍 Buxoro\n"
            "💰 Narxi: 380 000 so'm\n"
            "📞 Tel: +998 90 333 33 33"
        )

    elif text == "4-mehmonxona":
        await message.answer(
            "🏨 Palace Inn\n"
            "📍 Xiva\n"
            "💰 Narxi: 450 000 so'm\n"
            "📞 Tel: +998 90 444 44 44"
        )

    elif text == "5-mehmonxona":
        await message.answer(
            "🏨 Asia Hotel\n"
            "📍 Andijon\n"
            "💰 Narxi: 350 000 so'm\n"
            "📞 Tel: +998 90 555 55 55"
        )

    elif text == "6-mehmonxona":
        await message.answer(
            "🏨 Royal Hotel\n"
            "📍 Namangan\n"
            "💰 Narxi: 390 000 so'm\n"
            "📞 Tel: +998 90 666 66 66"
        )

    elif text == "7-mehmonxona":
        await message.answer(
            "🏨 Comfort Hotel\n"
            "📍 Farg'ona\n"
            "💰 Narxi: 300 000 so'm\n"
            "📞 Tel: +998 90 777 77 77"
        )

    elif text == "8-mehmonxona":
        await message.answer(
            "🏨 Premium Hotel\n"
            "📍 Nukus\n"
            "💰 Narxi: 470 000 so'm\n"
            "📞 Tel: +998 90 888 88 88"
        )

    else:
        await message.answer("Iltimos, tugmalardan birini bosing.")

async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())