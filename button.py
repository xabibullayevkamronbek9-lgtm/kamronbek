import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery

API_TOKEN = '8589481661:AAH3tVxWUyYLJZMGL4n51MLtx-tjDLKCU9E'

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start_bot(message: types.Message):
    await message.answer("Salom! Bizning botimiz **Aviabot** ga xush kelibsiz ✈️\n\nIltimos, tilni tanlang:")

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🇺🇿 O‘zbekcha", callback_data="lang_uz"),
            InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"),
            InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en")
        ]
    ])
    await message.answer("Tilni tanlang:", reply_markup=keyboard)



@dp.callback_query(F.data.startswith('lang_'))
async def language_selected(callback_query: CallbackQuery):
    lang = callback_query.data.split("_")[1]
    await callback_query.answer(f"Tanlangan til: {lang.upper()}")

    travel_keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🇷🇺 Rossiya Federatsiyasi", callback_data="travel_russia")],
        [InlineKeyboardButton(text="🇹🇷 Turkiya Sayohat", callback_data="travel_turkey")],
        [InlineKeyboardButton(text="🎫 Tur Paketlar", callback_data="travel_tour")],
        [InlineKeyboardButton(text="🇺🇿 Uzbekistan ichida", callback_data="travel_uz")],
        [InlineKeyboardButton(text="🇪🇺 Yevropa", callback_data="travel_europe")]
    ])

    await callback_query.message.answer("Sayohat turini tanlang:", reply_markup=travel_keyboard)


@dp.callback_query(F.data.startswith('travel_'))
async def travel_selected(callback_query: CallbackQuery):
    choice = callback_query.data.split("_")[1]

    options = []
    if choice == "russia":
        options = ["UZ-Sankt-Peterburg", "Moskva", "Sochi", "Kazan", "Novosibirsk"]
    elif choice == "turkey":
        options = ["Istanbul", "Antaliya", "Anqara", "Bodrum", "Izmir"]
    elif choice == "tour":
        options = ["Tour Paket 1", "Tour Paket 2", "Tour Paket 3", "Tour Paket 4", "Tour Paket 5"]
    elif choice == "uz":
        options = ["Toshkent", "Samarqand", "Buxoro", "Farg‘ona", "Andijon", "Namangan",
                   "Xorazm", "Navoiy", "Qashqadaryo", "Surxondaryo", "Jizzax", "Sirdaryo"]
    elif choice == "europe":
        options = ["Paris", "Berlin", "Rome", "Madrid", "Amsterdam", "Prague", "Vienna", "Budapest", "Warsaw"]


    builder = []
    row = []
    for opt in options:
        row.append(InlineKeyboardButton(text=opt, callback_data=f"city_{opt}"))
        if len(row) == 2:
            builder.append(row)
            row = []
    if row:
        builder.append(row)

    keyboard = InlineKeyboardMarkup(inline_keyboard=builder)
    await callback_query.message.answer("Shahar yoki paketni tanlang:", reply_markup=keyboard)


# --- SHAHAR TANLANGANDA ---
@dp.callback_query(F.data.startswith('city_'))
async def city_selected(callback_query: CallbackQuery):
    city = callback_query.data.split("_", 1)[1]
    await callback_query.answer()
    await callback_query.message.answer(
        f"Siz {city} tanladingiz.\nBilet olish uchun admin bilan bog‘laning: @ou7x7"
    )



async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot, skip_updates=True)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot to'xtatildi")