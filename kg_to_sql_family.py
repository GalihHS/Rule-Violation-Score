#!/usr/bin/env python3

import sys
import os
import psycopg2
from psycopg2 import sql


# =========================
# CONFIGURATION DB
# =========================
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "family_medium",
    "user": "user",
    "password": "pwduser"
}

table_names = ["aunt", "brother", "daughter", "father", "husband", "mother", "nephew", "niece", "sister", "son", "uncle", "wife"]


# =========================
# UTILS
# =========================
def normalize_model(model_arg):
    if model_arg is None:
        return None
    if str(model_arg).lower() in ["0", "none", "null"]:
        return None
    return model_arg


def determine_tag(num_elements, model):
    if num_elements == 3 and model is None:
        return 0 #fact
    if num_elements == 5 and model is not None:
        return 1 #prediction
    return None


# =========================
# PARSING
# =========================
def parse_file(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    if not lines:
        raise ValueError("Input file is empty")

    split_lines = [line.split() for line in lines]

    lengths = set(len(x) for x in split_lines)

    if len(lengths) != 1:
        raise ValueError("All lines must have the same number of elements (3 or 5)")

    num_elements = lengths.pop()

    if num_elements not in [3, 5]:
        raise ValueError("Each line must have either 3 or 5 elements")

    return split_lines, num_elements


# =========================
# DATABASE
# =========================
def connect_db():
    return psycopg2.connect(**DB_CONFIG)

def create_tables(conn, table_list):
    with conn.cursor() as cur:
        for table_name in table_list:
            query = sql.SQL("""
            CREATE TABLE IF NOT EXISTS {} (
                            subject INT,
                            object INT,
                            rank INT,
                            score FLOAT,
                            tag INT,
                            model VARCHAR(200)
            )
        """).format(sql.Identifier(table_name))
            cur.execute(query)
    conn.commit()


def insert_row(conn, table, subject, obj, tag, model, k, score):
    query = f"""
        INSERT INTO {table} (subject, object, rank, score, tag, model)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    with conn.cursor() as cur:
        cur.execute(query, (subject, obj, k, score, tag, model))


# =========================
# MAIN LOGIC
# =========================
def process_file(file_path, model_arg):
    model = normalize_model(model_arg)

    data, num_elements = parse_file(file_path)

    tag = determine_tag(num_elements, model)

    conn = connect_db()

    create_tables(conn, table_names)

    try:
        for line in data:
            if num_elements == 5:
                k = int(line[0])
                score = float(line[1])
                subject = int(line[2])
                table = line[3]
                obj = int(line[4])
            else:
                k = None
                score = None
                subject = int(line[0])
                table = line[1]
                obj = int(line[2])

            insert_row(
                conn=conn,
                table=table,
                subject=subject,
                obj=obj,
                tag=tag,
                model=model,
                k=k,
                score = score
            )

        conn.commit()

    except Exception as e:
        conn.rollback()
        raise e

    finally:
        conn.close()


# =========================
# ENTRY POINT
# =========================
def main():
    if len(sys.argv) != 3:
        print("Usage: python kg_to_sql_family.py <kg_file_path> <model_name>")
        sys.exit(1)

    file_path = sys.argv[1]
    model_name = sys.argv[2]

    process_file(file_path, model_name)


if __name__ == "__main__":
    main()





"""

docker run --name family_medium \
  -e POSTGRES_DB=family_medium \
  -e POSTGRES_USER=user \
  -e POSTGRES_PASSWORD=pwduser \
  -p 5432:5432 \
  -d postgres

python kg_to_sql_family.py family_medium/train.txt 0
python kg_to_sql_family.py family_medium/preds_compgcn.txt compgcn
python kg_to_sql_family.py family_medium/preds_uniker.txt uniker
python kg_to_sql_family.py family_medium/preds_anyburl.txt anyburl

docker exec -it family_medium psql -U user -d family_medium


"""