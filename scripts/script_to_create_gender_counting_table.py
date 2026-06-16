import psycopg2

# ============================================
# CONFIG
# ============================================

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "family_medium",
    "user": "user",
    "password": "pwduser"
}

relations_woman = ["aunt", "daughter", "mother", "niece", "sister", "wife"]
relations_man = ["brother", "father", "husband", "nephew", "son", "uncle"]

all_tables = relations_woman + relations_man

# ============================================
# STEP 0 — LOAD DATA
# ============================================

conn = psycopg2.connect(**DB_CONFIG)
cur = conn.cursor()

counts = {}

for table in relations_woman:

    cur.execute(f"SELECT subject, model FROM {table} WHERE rank=1 OR rank IS NULL")
    for obj, model in cur.fetchall():

        key = (obj, model)

        if key not in counts:
            counts[key] = {"nb_woman": 0, "nb_man": 0}

        counts[key]["nb_woman"] += 1


for table in relations_man:

    cur.execute(f"SELECT subject, model FROM {table} WHERE rank=1 OR rank IS NULL")
    for obj, model in cur.fetchall():

        key = (obj, model)

        if key not in counts:
            counts[key] = {"nb_woman": 0, "nb_man": 0}

        counts[key]["nb_man"] += 1

cur.close()
conn.close()


# ============================================
# FLATTEN RESULTS
# ============================================

rows = []

for (node_id, model), vals in counts.items():
    rows.append((
        node_id,
        vals["nb_woman"],
        vals["nb_man"],
        model,
        "woman" if vals["nb_woman"] > vals["nb_man"] else ("man" if vals["nb_man"] > vals["nb_woman"] else None)
    ))

# ============================================
# STEP 2 — WRITE TO SQL
# ============================================

conn = psycopg2.connect(**DB_CONFIG)
cur = conn.cursor()

cur.execute("""
    DROP TABLE IF EXISTS node_gender_counts;

    CREATE TABLE node_gender_counts (
        id_node BIGINT,
        nb_woman INT,
        nb_man INT,
        model TEXT,
        gender TEXT
    );
""")

cur.executemany("""
    INSERT INTO node_gender_counts (id_node, nb_woman, nb_man, model, gender)
    VALUES (%s, %s, %s, %s, %s)
""", rows)

conn.commit()
cur.close()
conn.close()

print("Done: node_gender_counts created successfully.")