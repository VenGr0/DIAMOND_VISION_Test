# БЫСТРЫЙ СТАРТ

## Установка зависимостей

```bash
pip install dnspython requests
```

или по отдельности:

```bash
pip install dnspython   # для email_validator.py
pip install requests    # для telegram_sender.py
```

---

## 📧 Email Domain Validator

**Проверка одного email:**
```bash
python email_validator.py user@gmail.com
```

**Проверка нескольких emails:**
```bash
python email_validator.py user@gmail.com admin@company.com test@example.org
```

**Проверка из файла:**
```bash
python email_validator.py emails.txt
```

**Формат файла (emails.txt):**
```
user@gmail.com
admin@company.com
test@example.org
```

---

## 🤖 Telegram Message Sender

**Требуемые параметры:**
- `BOT_TOKEN` - токен бота (получить от @BotFather)
- `CHAT_ID` - ID чата для отправки
- `FILE_PATH` - путь к .txt файлу с текстом

**Пример использования:**
```bash
python telegram_sender.py 123456789:ABCdefGHIjklmnoPQRstuvwxyz 987654321 message.txt
```

**Как получить токен и chat_id:**
1. Напишите [@BotFather](https://t.me/BotFather)
2. Создайте нового бота (команда `/newbot`)
3. Получите `BOT_TOKEN`
4. Добавьте бота в чат
5. Отправьте сообщение боту
6. Откройте: `https://api.telegram.org/botBOT_TOKEN/getUpdates`
7. Найдите `"chat":{"id":...}` - это ваш `CHAT_ID`

---

## 📋 Архитектурная документация

Откройте файл `ARCHITECTURE.md` для ознакомления с:
- Описанием архитектуры системы
- Компонентами и их ролью
- Стратегией ротации email-адресов
- Мониторингом и аналитикой
- Анализом рисков
- Оценкой стоимости инфраструктуры

---

## 📁 Структура файлов

```
.
├── email_validator.py              # Основной скрипт проверки email-доменов
├── README_EMAIL_VALIDATOR.md       # Подробная инструкция
├── telegram_sender.py              # Основной скрипт отправки в Telegram
├── README_TELEGRAM_SENDER.md       # Подробная инструкция
├── ARCHITECTURE.md                 # Архитектурная документация
├── TEST_REPORT.md                  # Отчет о тестировании
├── QUICKSTART.md                   # Этот файл
├── test_emails.txt                 # Пример файла с email-адресами
├── test_message.txt                # Пример файла с сообщением
├── test_telegram_sender.py         # Unit-тесты
└── run_all_tests.py               # Интеграционные тесты
```

---

## 🧪 Тестирование

**Запустить все тесты:**
```bash
python run_all_tests.py
```

**Запустить unit-тесты telegram_sender:**
```bash
python test_telegram_sender.py
```

---

## 🔍 Примеры использования

### Проверка email-адресов перед рассылкой

```bash
# Создать файл emails.txt с адресами
echo user@gmail.com > emails.txt
echo admin@company.com >> emails.txt
echo test@invalid.com >> emails.txt

# Проверить все адреса
python email_validator.py emails.txt
```

### Отправка уведомления в Telegram

```bash
# Создать файл message.txt
echo "Рассылка отправлена успешно!" > message.txt

# Отправить в Telegram
python telegram_sender.py YOUR_TOKEN YOUR_CHAT_ID message.txt
```

---

## 📞 Поддержка

Все скрипты содержат встроенную справку:

```bash
python email_validator.py          # показать справку
python telegram_sender.py          # показать справку
```

Читайте подробные инструкции в `README_*.md` файлах.

---

## ✅ Готово к использованию!

Все компоненты протестированы и готовы к использованию в production.
