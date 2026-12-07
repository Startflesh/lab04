import psycopg2


class DatabaseConnection:
    def __init__(self, host="localhost", port=5432, dbname="autoservice_db",
                 user="postgres", password="12182771vzpTJ"):
        self.params = {
            "host": host,
            "port": port,
            "dbname": dbname,
            "user": user,
            "password": password,
        }
        self.conn = None

    def connect(self):
        try:
            self.conn = psycopg2.connect(**self.params)
            print("Успішне підключення до autoservice_db")
        except Exception as e:
            print(f"Помилка підключення: {e}")

    def disconnect(self):
        if self.conn:
            self.conn.close()
            print("З'єднання закрито")

    def execute(self, query, params=None, fetch=False):
        try:
            with self.conn.cursor() as cur:
                cur.execute(query, params)
                data = cur.fetchall() if fetch else None
                self.conn.commit()
                return data if fetch else True
        except Exception as e:
            self.conn.rollback()
            print(f"Помилка SQL: {e}")
            return [] if fetch else False



