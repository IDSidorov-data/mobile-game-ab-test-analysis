# --- 3. Извлечение и агрегация данных с помощью SQL ---
# Пишем основной SQL-запрос для извлечения сырых данных и расчета ключевых метрик.
# Это позволяет перенести основную нагрузку по агрегации на сторону БД.

query_final_metrics = """
SELECT 
    version, 
    COUNT(userid) AS total_users,
    SUM(CAST(retention_1 AS INTEGER)) AS retained_users_d1,
    SUM(CAST(retention_7 AS INTEGER)) AS retained_users_d7,
    SUM(CAST(retention_1 AS INTEGER)) * 100.0 / COUNT(userid) AS retention_rate_d1,
    SUM(CAST(retention_7 AS INTEGER)) * 100.0 / COUNT(userid) AS retention_rate_d7
FROM 
    cookie_cats
GROUP BY 
    version;
"""

# Выполняем запрос и загружаем результат в Pandas DataFrame
df_metrics = pd.read_sql(query_final_metrics, engine)

print("Данные из SQL успешно получены:")
df_metrics