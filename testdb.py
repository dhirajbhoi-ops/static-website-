import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="studentdb",
        user="postgres",
        password="python@555"
    )

    print("Connected successfully!")

except Exception as e:
    print(e)