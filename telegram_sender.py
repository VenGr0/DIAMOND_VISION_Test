#!/usr/bin/env python3
"""
Telegram Message Sender
Отправляет текст из файла .txt в приватный Telegram-чат через бота
"""

import sys
import requests
from typing import Optional


def send_to_telegram(
    bot_token: str,
    chat_id: str,
    message: str,
    parse_mode: str = 'HTML'
) -> bool:
    """
    Отправляет сообщение в Telegram через бота.
    
    Args:
        bot_token: токен бота (от @BotFather)
        chat_id: ID чата/пользователя
        message: текст сообщения
        parse_mode: формат разметки ('HTML' или 'Markdown')
        
    Returns:
        True если успешно, False если ошибка
    """
    url = f'https://api.telegram.org/bot{bot_token}/sendMessage'
    
    # Если сообщение больше лимита (4096 символов), разбиваем на части
    max_length = 4096
    
    if len(message) <= max_length:
        payload = {
            'chat_id': chat_id,
            'text': message,
            'parse_mode': parse_mode
        }
        
        try:
            response = requests.post(url, json=payload, timeout=10)
            response.raise_for_status()
            print(f'[+] Сообщение отправлено в чат {chat_id}')
            return True
        except requests.exceptions.RequestException as e:
            print(f'[-] Ошибка при отправке: {e}')
            return False
    else:
        # Отправляем большое сообщение частями
        parts = [message[i:i+max_length] for i in range(0, len(message), max_length)]
        
        for idx, part in enumerate(parts, 1):
            payload = {
                'chat_id': chat_id,
                'text': part,
                'parse_mode': parse_mode
            }
            
            try:
                response = requests.post(url, json=payload, timeout=10)
                response.raise_for_status()
                print(f'[+] Часть {idx}/{len(parts)} отправлена')
            except requests.exceptions.RequestException as e:
                print(f'[-] Ошибка при отправке части {idx}: {e}')
                return False
        
        print(f'[+] Все {len(parts)} части сообщения отправлены в чат {chat_id}')
        return True


def read_text_file(filepath: str) -> Optional[str]:
    """Читает текст из файла."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f'[-] Ошибка: файл "{filepath}" не найден')
        return None
    except Exception as e:
        print(f'[-] Ошибка при чтении файла: {e}')
        return None


def main():
    """Основная функция."""
    # Проверяем аргументы
    if len(sys.argv) < 4:
        print('Использование:')
        print('  python telegram_sender.py <BOT_TOKEN> <CHAT_ID> <FILE_PATH>')
        print('')
        print('Аргументы:')
        print('  BOT_TOKEN   - токен бота от @BotFather')
        print('  CHAT_ID     - ID чата или пользователя (число или @username)')
        print('  FILE_PATH   - путь к .txt файлу с текстом')
        print('')
        print('Примеры:')
        print('  python telegram_sender.py 123456789:ABCdefGHIjklmnoPQRstuvwxyz 987654321 message.txt')
        print('  python telegram_sender.py 123456789:ABCdefGHIjklmnoPQRstuvwxyz @my_chat message.txt')
        print('')
        print('Как получить BOT_TOKEN:')
        print('  1. Напишите @BotFather в Telegram')
        print('  2. Введите команду /newbot')
        print('  3. Следуйте инструкциям')
        print('')
        print('Как получить CHAT_ID:')
        print('  1. Добавьте бота в нужный чат')
        print('  2. Отправьте любое сообщение')
        print('  3. Откройте: https://api.telegram.org/botBOT_TOKEN/getUpdates')
        print('  4. Найдите chat.id в ответе')
        sys.exit(1)
    
    bot_token = sys.argv[1]
    chat_id = sys.argv[2]
    file_path = sys.argv[3]
    
    # Читаем текст из файла
    print(f'Читаем файл: {file_path}...')
    text = read_text_file(file_path)
    
    if text is None:
        sys.exit(1)
    
    if not text.strip():
        print('[-] Файл пуст')
        sys.exit(1)
    
    print(f'Текст прочитан ({len(text)} символов)')
    
    # Отправляем в Telegram
    print(f'Отправляем в Telegram (чат: {chat_id})...')
    success = send_to_telegram(bot_token, chat_id, text)
    
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
