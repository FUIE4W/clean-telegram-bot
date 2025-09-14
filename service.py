import requests
import json
import settings


def user_telegram_user(telegram_user: str, chat_id: str):
    url = f"{settings.CLEAN_API_URL}api/v1/users/telegram-user/"

    payload = json.dumps({
        "telegram_username": telegram_user,
        "chat_id": chat_id
    })
    headers = {
        'Content-Type': 'application/json'
    }

    response = requests.request("POST", url, headers=headers, data=payload)
    return response
