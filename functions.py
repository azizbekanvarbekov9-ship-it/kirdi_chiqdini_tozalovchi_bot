from aiogram.types import Message


# Kirgan odamga 👋 ni yuborada
async def kirganga(message: Message):
    for user in message.new_chat_members:
        await message.answer(f"Hi, {user.full_name} 👋")


# Chiqgan odamga 👋 ni yuborada
async def chiqganga(message: Message):
    user = message.left_chat_member
    await message.answer(f"By by, {user.full_name} 👋")
