#!/usr/bin/env python3
"""
Email Domain Validator
Проверяет наличие MX-записей для email-доменов
"""

import dns.resolver
import dns.exception
import sys
from typing import List, Dict, Tuple


def check_mx_records(domain: str) -> Tuple[str, str]:
    """
    Проверяет наличие MX-записей для домена.
    
    Returns:
        Tuple (status, message)
        status: 'valid' | 'no_domain' | 'no_mx'
        message: описание статуса
    """
    try:
        # Проверяем наличие MX-записей
        mx_records = dns.resolver.resolve(domain, 'MX')
        if mx_records:
            mx_list = [str(rdata.exchange) for rdata in mx_records]
            return 'valid', f'домен валиден (MX: {", ".join(mx_list)})'
    except dns.resolver.NXDOMAIN:
        return 'no_domain', 'домен отсутствует'
    except dns.resolver.NoAnswer:
        return 'no_mx', 'MX-записи отсутствуют или некорректны'
    except dns.exception.Timeout:
        return 'timeout', 'timeout при проверке'
    except Exception as e:
        return 'error', f'ошибка: {str(e)}'
    
    return 'no_mx', 'MX-записи отсутствуют или некорректны'


def validate_emails(emails: List[str]) -> List[Dict]:
    """
    Проверяет список email-адресов.
    
    Args:
        emails: список email-адресов
        
    Returns:
        список результатов с статусом для каждого адреса
    """
    results = []
    
    for email in emails:
        email = email.strip()
        if not email:
            continue
            
        # Извлекаем домен из email
        if '@' not in email:
            results.append({
                'email': email,
                'domain': 'N/A',
                'status': 'invalid_format',
                'message': 'некорректный формат email'
            })
            continue
        
        domain = email.split('@')[1]
        status, message = check_mx_records(domain)
        
        results.append({
            'email': email,
            'domain': domain,
            'status': status,
            'message': message
        })
    
    return results


def print_results(results: List[Dict]) -> None:
    """Выводит результаты проверки в удобном формате."""
    print('\n' + '='*70)
    print('РЕЗУЛЬТАТЫ ПРОВЕРКИ EMAIL-ДОМЕНОВ')
    print('='*70 + '\n')
    
    for result in results:
        email = result['email']
        domain = result['domain']
        status = result['status']
        message = result['message']
        
        # Определяем символ статуса
        status_symbol = {
            'valid': '[+]',
            'no_domain': '[-]',
            'no_mx': '[!]',
            'timeout': '[?]',
            'error': '[E]',
            'invalid_format': '[-]'
        }.get(status, '[?]')
        
        print(f'{status_symbol} {email}')
        print(f'  Домен: {domain}')
        print(f'  Статус: {message}')
        print()
    
    print('='*70)


def read_emails_from_file(filepath: str) -> List[str]:
    """Читает список email-адресов из файла (по одному на строку)."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.readlines()
    except FileNotFoundError:
        print(f'Ошибка: файл "{filepath}" не найден')
        sys.exit(1)
    except Exception as e:
        print(f'Ошибка при чтении файла: {e}')
        sys.exit(1)


def main():
    """Основная функция."""
    if len(sys.argv) < 2:
        print('Использование:')
        print('  python email_validator.py <файл_с_email>')
        print('  python email_validator.py email1@example.com email2@test.com ...')
        print('\nПример файла (emails.txt):')
        print('  user@gmail.com')
        print('  admin@company.com')
        print('  test@invalid-domain-xyz.com')
        sys.exit(1)
    
    # Определяем источник email-адресов
    if len(sys.argv) == 2 and sys.argv[1].endswith('.txt'):
        # Читаем из файла
        emails = read_emails_from_file(sys.argv[1])
    else:
        # Читаем из аргументов командной строки
        emails = sys.argv[1:]
    
    # Проверяем email-адреса
    results = validate_emails(emails)
    
    # Выводим результаты
    print_results(results)
    
    # Статистика
    valid_count = sum(1 for r in results if r['status'] == 'valid')
    invalid_count = len(results) - valid_count
    
    print(f'\nВсего проверено: {len(results)}')
    print(f'Валидных доменов: {valid_count}')
    print(f'Проблемных доменов: {invalid_count}')


if __name__ == '__main__':
    main()
