import pandas as pd
from sqlalchemy import create_engine
import sys

# --- НАСТРОЙКИ ПОДКЛЮЧЕНИЯ ---
# Это "строка подключения". Она говорит SQLAlchemy, как найти нашу базу данных.
# Формат: postgresql://<пользователь>:<пароль>@<хост>:<порт>/<название_бд>
DB_USER = "test_user"
DB_PASSWORD = "test_password"
DB_HOST = "localhost"
DB_PORT = "5433"  # Важно: используем порт, который мы указали в docker-compose.yml
DB_NAME = "ab_test_db"
TABLE_NAME = "cookie_cats"  # Название таблицы, которую мы создадим
CSV_PATH = "cookie_cats.csv"  # Путь к нашему файлу с данными

# Собираем строку подключения
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# --- ETL ПРОЦЕСС ---
try:
    # 1. EXTRACT: Читаем данные из CSV файла в Pandas DataFrame
    print(f"Шаг 1: Чтение данных из {CSV_PATH}...")
    df = pd.read_csv(CSV_PATH)
    print(f"Успешно прочитано {len(df)} строк.")

    # 2. LOAD: Загружаем данные в PostgreSQL
    print("Шаг 2: Подключение к базе данных...")
    # Создаем "движок" (engine) для подключения к базе
    engine = create_engine(DATABASE_URL)

    print(f"Шаг 3: Загрузка данных в таблицу '{TABLE_NAME}'...")
    # Используем метод to_sql, чтобы загрузить DataFrame в SQL таблицу
    # if_exists='replace': если таблица уже существует, мы ее удалим и создадим заново.
    # Это удобно для разработки, чтобы можно было перезапускать скрипт.
    df.to_sql(TABLE_NAME, engine, if_exists="replace", index=False)

    print("--- УСПЕХ! ---")
    print(
        f"Данные успешно загружены в таблицу '{TABLE_NAME}' в базе данных '{DB_NAME}'."
    )

except FileNotFoundError:
    print(
        f"ОШИБКА: Файл {CSV_PATH} не найден. Убедись, что он лежит в той же папке, что и скрипт.",
        file=sys.stderr,
    )
except Exception as e:
    print(f"Произошла ошибка: {e}", file=sys.stderr)
