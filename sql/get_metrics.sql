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

# Используем единое, понятное имя для нашего DataFrame
df_metrics = pd.read_sql(query_final_metrics, engine)

print("Ячейка 3: Данные из SQL успешно получены.")
print(df_metrics)