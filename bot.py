
import os
import asyncio
import logging
from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.enums.chat_member_status import ChatMemberStatus
from aiogram.types import FSInputFile

# ====== CONFIG ======
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_USERNAME = os.getenv("CHANNEL_USERNAME")  # например "@my_channel"
MAGNET_FILE_PATH = os.getenv("MAGNET_FILE_PATH")  # например "magnet.pdf" (опционально)
MAGNET_LINK = os.getenv("MAGNET_LINK")            # например "https://example.com/lead" (опционально)

if not BOT_TOKEN or not CHANNEL_USERNAME:
    raise RuntimeError("Нужно выставить переменные окружения BOT_TOKEN и CHANNEL_USERNAME")

# ====== LOGGING ======
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ====== BOT ======
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
router = Router()
dp.include_router(router)

def start_kb() -> InlineKeyboardBuilder:
    kb = InlineKeyboardBuilder()
    kb.button(text="➡️ Подписаться на канал", url=f"https://t.me/{CHANNEL_USERNAME.lstrip('@')}")
    kb.button(text="✅ Подписался", callback_data="check_sub")
    kb.adjust(1)
    return kb

@router.message(CommandStart())
async def on_start(message: Message):
    await message.answer(
        "Привет! Подарок выдам после подписки на канал 👇",
        reply_markup=start_kb().as_markup()
    )

async def is_subscribed(user_id: int) -> bool:
    try:
        member = await bot.get_chat_member(chat_id=CHANNEL_USERNAME, user_id=user_id)
        return member.status in {
            ChatMemberStatus.MEMBER,
            ChatMemberStatus.ADMINISTRATOR,
            ChatMemberStatus.OWNER,
        }
    except Exception as e:
        logger.exception("Ошибка проверки подписки: %s", e)
        return False

@router.callback_query(F.data == "check_sub")
async def on_check_sub(call: CallbackQuery):
    user_id = call.from_user.id
    if await is_subscribed(user_id):
        # Отдаём подарок
        if MAGNET_FILE_PATH and os.path.exists(MAGNET_FILE_PATH):
            try:
                doc = FSInputFile(MAGNET_FILE_PATH)
                await call.message.answer_document(
                    document=doc,
                    caption="Держи твой подарок 🎁"
                )
            except Exception as e:
                await call.message.answer(f"Не получилось отправить файл: {e}\nПопробуй ещё раз.")
        elif MAGNET_LINK:
            await call.message.answer(f"🎁 Вот твой подарок: {MAGNET_LINK}")
        else:
            await call.message.answer(
                "Подарок не настроен. Админ должен задать MAGNET_FILE_PATH или MAGNET_LINK."
            )
    else:
        await call.message.edit_text(
            "Похоже, ты ещё не подписан(а). Подпишись и жми «Подписался» 😉",
            reply_markup=start_kb().as_markup()
        )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
