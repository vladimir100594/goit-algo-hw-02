import queue
import random
import time

# Створити чергу заявок
request_queue = queue.Queue()

# Лічильник для унікальних номерів заявок
request_counter = 0


def generate_request():
    """
    Функція для генерації нової заявки та додавання її до черги
    """
    global request_counter
    request_counter += 1
    request_id = request_counter
    request_data = {
        "id": request_id,
        "timestamp": time.time(),
        "description": f"Заявка #{request_id}"
    }
    request_queue.put(request_data)
    print(f"✓ Створено нову заявку: {request_data['description']}")


def process_request():
    """
    Функція для обробки заявки з черги
    """
    if not request_queue.empty():
        request = request_queue.get()
        print(f"⚙ Обробляється заявка: {request['description']} (ID: {request['id']})")
        # Імітація обробки заявки
        time.sleep(0.5)
        print(f"✓ Заявку {request['description']} успішно оброблено!")
    else:
        print("⚠ Черга пуста, немає заявок для обробки")


def main():
    """
    Головний цикл програми
    """
    print("=" * 50)
    print("Система обробки заявок сервісного центру")
    print("=" * 50)
    print("\nКоманди:")
    print("  Enter - створити нову заявку")
    print("  'process' або 'p' - обробити заявку")
    print("  'status' або 's' - показати стан черги")
    print("  'auto' або 'a' - автоматичний режим")
    print("  'exit' або 'q' - вийти з програми")
    print("=" * 50)
    
    try:
        while True:
            print(f"\n[Заявок у черзі: {request_queue.qsize()}]")
            user_input = input("Введіть команду: ").strip().lower()
            
            if user_input in ['exit', 'q']:
                print("\n👋 Завершення роботи програми...")
                break
            
            elif user_input in ['process', 'p']:
                process_request()
            
            elif user_input in ['status', 's']:
                queue_size = request_queue.qsize()
                print(f"📊 Статус черги: {queue_size} заявок очікує обробки")
            
            elif user_input in ['auto', 'a']:
                print("\n🤖 Автоматичний режим (10 ітерацій)")
                print("Натисніть Ctrl+C для виходу з автоматичного режиму\n")
                for i in range(10):
                    # Випадково генеруємо або обробляємо заявку
                    action = random.choice(['generate', 'generate', 'process'])
                    
                    if action == 'generate':
                        generate_request()
                    else:
                        process_request()
                    
                    time.sleep(1)
                
                print("\n✓ Автоматичний режим завершено")
            
            else:
                # При натисканні Enter або будь-якому іншому вводі - створюємо заявку
                generate_request()
    
    except KeyboardInterrupt:
        print("\n\n👋 Програму перервано користувачем")
    
    finally:
        # Обробляємо всі залишкові заявки
        if not request_queue.empty():
            print(f"\n📋 Обробка залишкових заявок ({request_queue.qsize()})...")
            while not request_queue.empty():
                process_request()
        
        print("\n✓ Програму завершено. Всі заявки оброблено!")


if __name__ == "__main__":
    main()
