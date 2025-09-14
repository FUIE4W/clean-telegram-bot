import sys
from aiogram import Bot, Dispatcher
import asyncio
import logging
import settings
from handlers import router



async def main():
    bot = Bot(settings.TOKEN_API)
    dp = Dispatcher()

    dp.include_router(router)
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())