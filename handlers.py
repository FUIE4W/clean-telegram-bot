from aiogram import Router, types
from service import user_telegram_user

router = Router()


@router.message()
async def start_handler(message: types.Message):
    chat_id = message.chat.id
    telegram = message.from_user.username
    user = user_telegram_user(telegram, chat_id)
    if user.status_code == 400:
        return await message.answer("Такой пользователь не найден")
    if user.status_code == 200:
        user_data = user.json()

        text = (f"Здравствуйте, {user_data.get("company_name")}. "
                f"Ваша компания - {user_data.get("employee_first_name")}. "
                f"Просмотрите свои заказы.")

        return await message.answer(text)
