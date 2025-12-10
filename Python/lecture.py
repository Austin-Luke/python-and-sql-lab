import psycopg2
connection = psycopg2.connect(
    database="test_db"
)

cursor = connection.cursor()

cursor.execute("SELECT * FROM people")
print(cursor.fetchall())

cursor.execute("SELECT * FROM people WHERE id = %s", [2])
print(cursor.fetchone())

cursor.execute("INSERT INTO people (first_name, age) VALUES (%s, %s)", ['Matt', 43])
connection.commit()

cursor.execute("DELETE FROM people WHERE id = %s", [2])
connection.commit()

cursor.execute("UPDATE people SET first_name = %s, age = %s WHERE id = %s", ['Matt', 43, 20])
connection.commit()

# close connection
connection.close()

