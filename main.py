import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Вставьте сюда токен, который дали в BotFather
TOKEN = "ВАШ_ТОКЕН"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Я AI-диспетчер. Напиши 'статус', чтобы проверить заявку.")

@dp.message()
async def echo(message: types.Message):
    # Тут будет логика вашего AI
    if "статус" in message.text.lower():
        await message.answer("Ваша заявка находится в работе (ID: 12345).")
    else:
        await message.answer("Я получил ваше сообщение: " + message.text)

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())