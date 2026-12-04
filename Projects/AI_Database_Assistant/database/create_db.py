from tool.db_connection import get_connection
    
conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(100),
    salary INTEGER,
    city VARCHAR(100)
);
""")

employees = [
    ("Rahul", "IT", 60000, "Pune"),
    ("Amit", "HR", 40000, "Mumbai"),
    ("Priya", "IT", 75000, "Pune"),
    ("Sneha", "Finance", 55000, "Nashik"),
    ("Vikas", "IT", 45000, "Mumbai")
]

cursor.executemany("""
INSERT INTO employees (name, department, salary, city)
VALUES (%s, %s, %s, %s)
""", employees)

conn.commit()

cursor.close()
conn.close()

print("PostgreSQL table created successfully!")