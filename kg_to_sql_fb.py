#!/usr/bin/env python3

import sys
import os
import psycopg2
from psycopg2 import sql
from get_table_names import get_table_names

# =========================
# CONFIGURATION DB
# =========================
DB_CONFIG = {
    "host": "localhost",
    "port": 5433,
    "dbname": "fb15k237",
    "user": "user",
    "password": "pwduser"
}
mln_rule_file = "fb15k-237_modified/MLN_rule.txt"
train_file = "fb15k-237_modified/train.txt"
table_names = get_table_names(mln_rule_file,train_file) #All the relations in fb15k-237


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
                            subject VARCHAR(50),
                            object VARCHAR(50),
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
                subject = line[2]
                table = line[3]
                obj = line[4]
            else:
                k = None
                score = None
                subject = line[0]
                table = line[1]
                obj = line[2]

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
        print("Usage: python kg_to_sql_fb.py <kg_file_path> <model_name>")
        sys.exit(1)

    file_path = sys.argv[1]
    model_name = sys.argv[2]

    process_file(file_path, model_name)


if __name__ == "__main__":
    main()





"""

docker run --name fb15k237 \
  -e POSTGRES_DB=fb15k237 \
  -e POSTGRES_USER=user \
  -e POSTGRES_PASSWORD=pwduser \
  -p 5433:5432 \
  -d postgres

python kg_to_sql_fb.py fb15k-237_modified/train.txt 0
python kg_to_sql_fb.py fb15k-237_modified/preds_compgcn.txt compgcn
python kg_to_sql_fb.py fb15k-237_modified/preds_anyburl.txt anyburl
python kg_to_sql_fb.py fb15k-237_modified/preds_expressgnn.txt expressgnn

docker exec -it fb15k237 psql -U user -d fb15k237

"""