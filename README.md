# 🛍 shop-assistant-bot — Telegram-бот помощник интернет-магазина

Бот на **aiogram 3.x** (Python 3.12+): отслеживание заказа по номеру, FAQ на
inline-кнопках, связь с оператором (пересылка обращения менеджеру), `/myorders` с
простой авторизацией по номеру телефона. Состояния — в **Redis или in-memory**,
запуск — **webhook или long polling**.

## ✨ Возможности
- 📦 **Статус заказа** по номеру (валидация: только цифры, длина 5–6). Имитация бэкенда — в `data.py`.
- ❓ **FAQ** на inline-кнопках (возврат, доставка, оплата, гарантия) с навигацией «назад».
- 🧑‍💻 **Оператор**: пользователь пишет сообщение → бот пересылает его менеджеру с username.
- 🧾 **/myorders**: запрос контакта (request_contact) → показ заказов по номеру телефона.
- 🗄 FSM-хранилище: **Redis** (`REDIS_URL`) или in-memory — переключается переменной.
- 🌐 Запуск: **webhook** (`WEBHOOK_URL`, для Render Web Service) или **long polling** — по умолчанию.

## 📁 Структура
```
shop-assistant-bot/
├── bot.py          # вход: выбор storage (Redis/memory) и режима (webhook/polling)
├── config.py       # BOT_TOKEN, MANAGER_CHAT_ID, REDIS_URL, WEBHOOK_URL, PORT
├── data.py         # имитация магазина: заказы, статусы, поиск по телефону
├── faq.py          # контент FAQ
├── states.py       # FSM (Track, Support)
├── keyboards.py    # меню, FAQ, запрос контакта
├── handlers/       # orders.py · info.py · support.py · common.py
├── requirements.txt · .env.example · Dockerfile · render.yaml
```

## 🧪 Демо-заказы для проверки
`100245` (в доставке), `100312` (собирается), `100190` (получен). Телефон для `/myorders`:
`+79000000001` (вернёт два заказа).

## 🚀 Локальный запуск (Python 3.12+)
```powershell
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env        # впишите BOT_TOKEN и MANAGER_CHAT_ID; WEBHOOK_URL оставьте пустым
python bot.py                 # запустится в режиме long polling
```

## ☁️ Деплой на Render.com (webhook)
1. Запушьте репозиторий на GitHub.
2. Render → **New → Blueprint** (подхватит `render.yaml`, тип `web`).
3. **Environment**: `BOT_TOKEN`, `MANAGER_CHAT_ID`, и **`WEBHOOK_URL`** = публичный адрес
   сервиса (его выдаёт Render, напр. `https://shop-assistant-bot.onrender.com`).
   `WEBHOOK_PATH=/webhook`. Render передаёт `PORT` сам.
4. Deploy. Бот зарегистрирует webhook и будет принимать апдейты по HTTPS (healthcheck `/health`).

> **Polling-режим** (проще, без публичного URL): не задавайте `WEBHOOK_URL` — тогда тип
> сервиса можно сделать Background Worker, `startCommand: python bot.py`.
> **Redis** (для масштабирования FSM): добавьте Render Key Value / Upstash и впишите `REDIS_URL`.

## 🌐 Свой домен
В Render: **Settings → Custom Domains** → добавьте `bot.site.ru`, пропишите CNAME у регистратора,
затем обновите `WEBHOOK_URL` на новый домен и передеплойте.

## 🐳 Docker
```bash
docker build -t shop-assistant-bot . && docker run --env-file .env shop-assistant-bot
```

## 🔧 Git
```powershell
git init && git add . && git commit -m "Initial commit: бот-помощник магазина"
git branch -M main
git remote add origin https://github.com/bladsvytro/shop-assistant-bot.git
git push -u origin main
```

## 📄 Лицензия
MIT — см. [LICENSE](LICENSE).
