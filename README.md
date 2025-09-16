
# TG Lead Magnet Bot (aiogram v3)

Бот проверяет подписку на канал и отправляет подарок (файл или ссылку).

## Быстрый старт (Railway, 24/7, бесплатно)

**Шаг 1. Создай бота и канал**
- В Telegram у @BotFather: /newbot → получи BOT_TOKEN.
- Канал должен быть публичным (иметь @username).
- Добавь бота админом в канал (права на управление достаточно).

**Шаг 2. Готовим репозиторий**
- Скопируй этот проект в свой GitHub (Upload files → перетащи файлы).
- Если хочешь отдавать файл — положи сюда `magnet.pdf` и закомить.

**Шаг 3. Railway**
- На railway.app → New Project → Deploy from GitHub Repo → выбери репозиторий.
- В Variables добавь:
  - BOT_TOKEN=твой_токен
  - CHANNEL_USERNAME=@username_канала
  - (опц.) MAGNET_FILE_PATH=magnet.pdf **или** MAGNET_LINK=https://твой-домен/lead
- В Settings → Start Command: `python bot.py` (если не подхватился).
- Нажми Deploy. Готово, бот онлайн 24/7.

**Проверка**
- Открой бота → /start → нажми «✅ Подписался» после подписки.
- Если не работает проверка — проверь, что канал публичный и бот админ.

## Локальный запуск (опционально)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export BOT_TOKEN=ВАШ_ТОКЕН
export CHANNEL_USERNAME=@username_канала
export MAGNET_LINK=https://example.com/lead   # или MAGNET_FILE_PATH=magnet.pdf
python bot.py
```

## Примечания
- Не публикуй реальные токены в открытых репозиториях.
- Для приватных каналов нужна другая логика — здесь рассчитано на публичный канал.
