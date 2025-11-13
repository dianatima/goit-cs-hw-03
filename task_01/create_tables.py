import psycopg2

DB_CFG = dict(host="db", dbname="hw02", user="postgres", password="567234", port=5432)

DDL = """
CREATE TABLE IF NOT EXISTS users (
    id       SERIAL PRIMARY KEY,
    fullname VARCHAR(100) NOT NULL,
    email    VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS status (
    id   SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS tasks (
    id          SERIAL PRIMARY KEY,
    title       VARCHAR(100) NOT NULL,
    description TEXT,
    status_id   INTEGER NOT NULL REFERENCES status(id) ON DELETE RESTRICT,
    user_id     INTEGER NOT NULL REFERENCES users(id)  ON DELETE CASCADE
);
"""

if __name__ == "__main__":
    with psycopg2.connect(**DB_CFG) as conn:
        conn.autocommit = True
        with conn.cursor() as cur:
            cur.execute(DDL)
    print("Tables ensured (users, status, tasks)")
