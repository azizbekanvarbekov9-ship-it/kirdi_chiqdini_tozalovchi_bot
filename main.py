import asyncio
from aiogram import Bot, Dispatcher, F
import functions

from config import TOKEN

bot = Bot(TOKEN)
dp = Dispatcher()


dp.message.register(functions.kirganga, F.new_chat_members)
dp.message.register(functions.chiqganga, F.left_chat_member)


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
