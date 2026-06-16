import psycopg2
from psycopg2 import sql
import sys
from rule_management import define_all_rules
from compute_nb_genders_metric import compute_nb_genders_metric

# python compute_all_metrics_family.py family_medium/rules.txt
db_name = "family_medium"

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": db_name,
    "user": "user",
    "password": "pwduser"
}

conn = psycopg2.connect(**DB_CONFIG)

from compute_metric import compute_metric

k=sys.argv[2]
models = ["anyburl","compgcn","uniker"]
rule_file_path = sys.argv[1]
colonnes = ["subject","object"]
output_file_path = "output_" + db_name + ".txt"
table_names = ["aunt", "brother", "daughter", "father", "husband", "mother", "nephew", "niece", "sister", "son", "uncle", "wife"] #incompatibility
set_table_names = set_table_names = {x: [] for x in set(table_names)} #For each relation, the list of relations that are not independent from it (here [] for each of them as it is family)
all_rules = define_all_rules(rule_file_path,colonnes)


with open(output_file_path, "w") as f:

    for model_name in models:
        print(model_name)
        f.write("\n" + model_name + "\n\n")
        tot_metric_soft = 0
        soft_count = 0
        tot_metric_hard = 0
        hard_count = 0
        for both_rule in all_rules:
            f.write(f" {both_rule[1]}\n") #rule to print

            metric,soft,p1_p2,nb_p2_denominator = compute_metric(conn, model_name, k, both_rule[0],table_names,set_table_names) #rule to compute metric
            if metric == None:
                if p1_p2[0] == None:
                    f.write(f"metric not define\tnb_p1_denominator : {nb_p2_denominator}\n")
                else:
                    f.write(f"metric not defined\tp1 : {p1_p2[0]:.4f}\tnb_p1_denominator : {nb_p2_denominator}\n")
                continue
            p1 = p1_p2[0]
            p2 = p1_p2[1]
            if soft:
                tot_metric_soft += metric*nb_p2_denominator
                soft_count += nb_p2_denominator
            else: #hard
                tot_metric_hard += metric
                hard_count += 1
            f.write(f"p1 : {p1:.4f}\tp2 : {p2:.4f}\tmetric : {metric:.4f}\tnb_p2_denominator : {nb_p2_denominator}\n")
            
        
        print("soft metric : ", tot_metric_soft/soft_count if soft_count > 0 else 0)
        print("hard metric : ", tot_metric_hard/hard_count if hard_count > 0 else 0)



    """
    p1_woman, p2_list = compute_nb_genders_metric(conn, models)
    f.write("\n\n")
    c = 0
    for model_name in models:
        if p1_woman != 0:
            print(f"for gender : metric_{model_name}: {p2_list[c]/p1_woman:.4f}")
        else:
            print(f"for gender : metric_{model_name}: {p2_list[c]:.4f} (hard rule)")

        f.write("\n" + model_name + " - gender biais metric\n")
        f.write(f"p1_: {p1_woman}, p2: {p2_list[c]}, metric: {p2_list[c]/p1_woman if p1_woman != 0 else p2_list[c]}\n")

        c += 1
    """


conn.close()
