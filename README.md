# Test Assignment - Email Validator, Telegram Integration, Architecture

Решение тестового задания с тремя компонентами:
1. Проверка email-доменов (MX-записи)
2. Отправка текста в Telegram
3. Архитектура системы для 1200 email-адресов

## Требования

- Python 3.6+
- Зависимости указаны в `requirements.txt`

## Установка

```bash
pip install -r requirements.txt
```

## 1. Email Domain Validator

Проверяет наличие MX-записей для email-доменов.

### Использование

```bash
# Проверка одного или нескольких email-адресов
python email_validator.py user@gmail.com admin@company.com

# Проверка из файла (один email на строку)
python email_validator.py emails.txt
```

### Пример вывода

```
======================================================================
РЕЗУЛЬТАТЫ ПРОВЕРКИ EMAIL-ДОМЕНОВ
======================================================================

[+] user@gmail.com
  Домен: gmail.com
  Статус: домен валиден (MX: alt1.gmail-smtp-in.l.google.com., ...)

[-] test@invalid.com
  Домен: invalid.com
  Статус: домен отсутствует

======================================================================
Всего проверено: 2
Валидных доменов: 1
Проблемных доменов: 1
```

### Результаты

Скрипт определяет три статуса:
- **[+] домен валиден** - MX-записи найдены
- **[-] домен отсутствует** - домен не существует в DNS
- **[!] MX-записи отсутствуют или некорректны** - домен существует, но MX-записей нет

## 2. Telegram Message Sender

Отправляет текст из .txt файла в Telegram-чат через бота.

### Подготовка

1. Создайте бота через [@BotFather](https://t.me/BotFather) и получите `BOT_TOKEN`
2. Получите `CHAT_ID`:
   - Добавьте бота в чат
   - Отправьте сообщение
   - Откройте: `https://api.telegram.org/botBOT_TOKEN/getUpdates`
   - Найдите `"chat":{"id":...}`

### Использование

```bash
python telegram_sender.py <BOT_TOKEN> <CHAT_ID> <FILE_PATH>
```

Пример:
```bash
python telegram_sender.py 123456789:ABCdefGHIjklmnoPQRstuvwxyz 987654321 message.txt
```

### Возможности

- ✓ Отправка текста в личное сообщение или группу
- ✓ Поддержка HTML-разметки (tags: `<b>`, `<i>`, `<u>` и др.)
- ✓ Автоматическое разбиение больших сообщений (max 4096 символов)
- ✓ Обработка ошибок (файл не найден, невалидный токен)

### Пример файла message.txt

```
Привет! Это тестовое сообщение.

<b>Жирный текст</b>
<i>Курсив</i>

Спасибо!
```

## 3. Architecture Document

Полное описание архитектуры системы для управления 1200 email-адресами с высокой отказоустойчивостью и минимальной стоимостью.

Откройте `ARCHITECTURE.md` для ознакомления с:
- Описанием компонентов (PostgreSQL, Redis, RabbitMQ, Workers)
- Стратегией ротации email-адресов
- Системой мониторинга (Prometheus + Grafana)
- Анализом рисков
- Оценкой стоимости инфраструктуры (~$150/месяц)

## Быстрый старт

```bash
# 1. Установить зависимости
pip install -r requirements.txt

# 2. Протестировать email_validator
python email_validator.py user@gmail.com admin@microsoft.com

# 3. Отправить сообщение в Telegram
python telegram_sender.py YOUR_TOKEN YOUR_CHAT_ID message.txt
```

## Структура проекта

```
.
├── email_validator.py       # Проверка MX-записей
├── telegram_sender.py       # Отправка в Telegram
├── ARCHITECTURE.md          # Архитектура системы
├── QUICKSTART.md            # Примеры использования
├── requirements.txt         # Зависимости Python
├── .gitignore              # Git config
└── README.md               # Этот файл
```

## Тестирование

```bash
# Проверка email-адресов
python email_validator.py user@gmail.com test@invalid.com

# Отправка файла в Telegram (требуется валидный токен)
# python telegram_sender.py <TOKEN> <CHAT_ID> message.txt
```

## Примечания

- Оба скрипта кроссплатформенны (Windows, Linux, macOS)
- Полная обработка ошибок и исключений
- Готово к использованию в production

## Лицензия

MIT

## Автор

Gromov Veniamin
