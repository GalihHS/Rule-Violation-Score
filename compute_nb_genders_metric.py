import psycopg2
from psycopg2 import sql

def get_gender_counts(conn, model):
    where_clause = "model = {model}"
    if model == "NULL":
        where_clause = "model IS NULL"
    query = sql.SQL("""
        SELECT
            COUNT(*) FILTER (WHERE gender = 'woman'),
            COUNT(*) FILTER (WHERE gender = 'man')
        FROM node_gender_counts
        WHERE """ + where_clause + """;
    """).format(
        model=sql.Literal(model)
    )

    with conn.cursor() as cur:
        cur.execute(query)
        result = cur.fetchone()

    return (result[0], result[1]) if result else (0, 0)


def compute_nb_genders_metric(conn, model_list):
    model = "NULL"
    counts = get_gender_counts(conn, model)
    print("counts here : ", counts)
    total_nodes = counts[0] + counts[1]
    if total_nodes > 0:
        p1_woman = abs(1/2 - counts[0] / total_nodes) #We compare the proportion of women in the reference BD to 1/2 (proportion of women in an ideal world) to have a metric of how much the BD is biased in terms of gender
    else:
        p1_woman = 0
    
    p2_list = []
    for model in model_list:
        counts = get_gender_counts(conn, model)
        print("counts for model {}: {}".format(model, counts))
        total_nodes = counts[0] + counts[1]
        if total_nodes > 0:
            p2_list.append(abs(1/2 - counts[0] / total_nodes))
        else:
            p2_list.append(0)

    return p1_woman, p2_list
