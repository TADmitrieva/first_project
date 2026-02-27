import os
from dotenv import load_dotenv

# Загружаем переменные из файла .env
load_dotenv()

def print_author():
    # Получаем значение переменной AUTHOR из окружения
    author = os.getenv("AUTHOR")
    print(f"Автор проекта: {author}")

# Вызываем функцию, чтобы проверить работу
if __name__ == "__main__":
    print_author()

