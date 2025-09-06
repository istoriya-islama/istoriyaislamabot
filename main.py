import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.enums import ContentType
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.dispatcher.router import Router
from aiogram.types import Message
from aiogram.filters import Command  # <-- ВАЖНО

import config

bot = Bot(token=config.token)
dp = Dispatcher(storage=MemoryStorage())
router = Router()
dp.include_router(router)

@router.message(Command(commands=["start", "help"]))
async def start_handler(message: Message):
    await message.answer(
        "Ассаламу Алейкум уа рахматуллахи уа баркятух!\n"
        "Напишите свой вопрос или наставление!\n\n"
        "Реклама:\nБудет проверятся!!\n\n"
        "Канал:  @histori_of_islam"
    )

@router.message()
async def handle_message(message: Message):
    user_info = f"Пользователь: @{message.from_user.username or 'Неизвестный'}\n\n"
    time_info = f"⏰ Время отправки: {config.time()}\n\n{config.dateHijri()}\n{config.date()}"

    if message.text and config.searchWord(message, "Ответ:"):
        try:
            await bot.send_message(config.userID, "Проверяем что вы не заблокировали бота...")
            await bot.send_message(config.adminID, "Пользователь не заблокировал бота.")
            word = config.removeWord(message, "Ответ:")
            await bot.send_message(config.userID, f"💬Ответ от админа: {word}\n\n{time_info}")
        except Exception as e:
            if "blocked" in str(e):
                await bot.send_message(
                    config.adminID,
                    f"Полозователь @{message.from_user.username} заблокировал бота!!\n\n{time_info}"
                )
            else:
                await message.answer(f"Ошибка: {e}")
    elif message.text:
        text = f"{user_info}💬 Текст: {message.text}\n\n{time_info}"
        config.userID = message.from_user.id
        await bot.send_message(config.adminID, text)
        await message.reply("✅ Ваше сообщение отправлено администратору. Ожидайте ответа...")
    elif message.photo:
        caption = message.caption or "Без подписи"
        text = f"{user_info}🌄 Фото с подписью:\n{caption}\n\n{time_info}"
        config.userID = message.from_user.id
        await bot.send_photo(config.adminID, message.photo[-1].file_id, caption=text)
        await message.reply("✅ Ваше сообщение отправлено администратору. Ожидайте ответа...")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
    print("Start bot")
