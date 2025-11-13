import psycopg2
from faker import Faker
from random import choice
from psycopg2.extras import execute_values

DB_CFG = dict(host="db", dbname="hw02", user="postgres", password="567234", port=5432)

STATUSES = ["new", "in progress", "completed"]

def upsert_statuses(cur):
    execute_values(
        cur,
        "INSERT INTO status(name) VALUES %s ON CONFLICT (name) DO NOTHING",
        [(s,) for s in STATUSES],
    )

def seed_users(cur, n=8):
    fake = Faker()
    data = [(fake.name(), fake.unique.email()) for _ in range(n)]
    execute_values(
        cur,
        "INSERT INTO users(fullname, email) VALUES %s ON CONFLICT (email) DO NOTHING RETURNING id",
        data,
        fetch=False,
    )

def fetch_ids(cur, table):
    cur.execute(f"SELECT id FROM {table}")
    return [row[0] for row in cur.fetchall()]

def seed_tasks(cur, n=30):
    user_ids = fetch_ids(cur, "users")
    cur.execute("SELECT id,name FROM status")
    statuses = cur.fetchall()
    data = []
    fake = Faker()
    for _ in range(n):
        uid = choice(user_ids)
        st_id = choice(statuses)[0]
        title = fake.sentence(nb_words=5)[:100]
        desc = fake.text(max_nb_chars=200)
        data.append((title, desc, st_id, uid))
    execute_values(
        cur,
        "INSERT INTO tasks(title, description, status_id, user_id) VALUES %s",
        data,
    )

if __name__ == "__main__":
    with psycopg2.connect(**DB_CFG) as conn:
        with conn.cursor() as cur:
            upsert_statuses(cur)
            seed_users(cur, n=8)
            seed_tasks(cur, n=30)
        conn.commit()
    print("Seed done (statuses, users, tasks)")
