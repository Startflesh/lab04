from database import DatabaseConnection

PASSWORD = "12182771vzpTJ"


def read_orders(db):
    rows = db.execute(
        """
        SELECT w.order_id,
               c.last_name || ' ' || c.first_name AS client,
               car.brand || ' ' || car.model || ' (' || car.license_plate || ')' AS car,
               s.service_name,
               m.last_name AS mechanic,
               w.status,
               w.total_cost
        FROM work_orders w
        JOIN cars car ON w.car_id = car.car_id
        JOIN clients c ON car.client_id = c.client_id
        JOIN mechanics m ON w.mechanic_id = m.mechanic_id
        JOIN services s ON w.service_id = s.service_id
        ORDER BY w.order_id;
        """,
        fetch=True,
    )
    if not rows:
        print("Замовлень немає.")
        return
    print("\nID | Клієнт | Авто | Послуга | Майстер | Статус | Сума")
    print("-" * 95)
    for r in rows:
        print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} грн")


def create_order(db):
    cars = db.execute("SELECT car_id, brand, model, license_plate FROM cars ORDER BY car_id", fetch=True)
    for c in cars:
        print(f"  [{c[0]}] {c[1]} {c[2]} ({c[3]})")
    car_id = int(input("ID авто: "))

    mechanics = db.execute("SELECT mechanic_id, last_name, specialization FROM mechanics ORDER BY mechanic_id", fetch=True)
    for m in mechanics:
        print(f"  [{m[0]}] {m[1]} ({m[2]})")
    mechanic_id = int(input("ID механіка: "))

    services = db.execute("SELECT service_id, service_name, base_price FROM services ORDER BY service_id", fetch=True)
    for s in services:
        print(f"  [{s[0]}] {s[1]} — {s[2]} грн")
    service_id = int(input("ID послуги: "))

    total_cost = float(input("Вартість (грн): "))
    notes = input("Примітка: ")

    res = db.execute(
        """
        INSERT INTO work_orders (car_id, mechanic_id, service_id, status, total_cost, notes)
        VALUES (%s, %s, %s, 'Pending', %s, %s)
        RETURNING order_id;
        """,
        (car_id, mechanic_id, service_id, total_cost, notes),
        fetch=True,
    )
    if res:
        print(f"Створено замовлення #{res[0][0]}")


def update_order(db):
    read_orders(db)
    order_id = int(input("\nID замовлення для оновлення: "))
    print("Статуси: Pending, In Progress, Completed, Cancelled")
    status = input("Новий статус: ").strip()
    total_cost = float(input("Нова вартість (грн): "))

    res = db.execute(
        """
        UPDATE work_orders
        SET status = %s, total_cost = %s
        WHERE order_id = %s
        RETURNING order_id;
        """,
        (status, total_cost, order_id),
        fetch=True,
    )
    if res:
        print(f"Замовлення #{res[0][0]} оновлено.")


def delete_order(db):
    read_orders(db)
    order_id = int(input("\nID замовлення для видалення: "))
    confirm = input("Підтвердити видалення? (так/ні): ").strip().lower()
    if confirm == "так":
        if db.execute("DELETE FROM work_orders WHERE order_id = %s;", (order_id,)):
            print(f"Замовлення #{order_id} видалено.")


def main():
    db = DatabaseConnection(password=PASSWORD)
    db.connect()
    if not db.conn:
        return

    while True:
        print("\n--- СТО: УПРАВЛІННЯ НАРЯД-ЗАМОВЛЕННЯМИ ---")
        print("1. Переглянути замовлення (Read)")
        print("2. Додати замовлення (Create)")
        print("3. Оновити замовлення (Update)")
        print("4. Видалити замовлення (Delete)")
        print("0. Вихід")

        choice = input("Обирай дію: ").strip()
        if choice == "1":
            read_orders(db)
        elif choice == "2":
            create_order(db)
        elif choice == "3":
            update_order(db)
        elif choice == "4":
            delete_order(db)
        elif choice == "0":
            break
        else:
            print("Невірна команда.")

    db.disconnect()


if __name__ == "__main__":
    main()



