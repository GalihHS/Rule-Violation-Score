import psycopg2
from psycopg2 import sql
import sys
from rule_management import define_all_rules
from get_table_names import get_table_names
from search_incompatibility import get_incompatibility
from compute_request.compute_p1_tot import compute_p1_tot 
from compute_request.compute_p1_contradict import compute_p1_contradict

# python compute_all_metrics_fb.py fb15k-237_modified/rules.txt
db_name = "fb15k237"

DB_CONFIG = {
    "host": "localhost",
    "port": 5433,
    "dbname": db_name,
    "user": "user",
    "password": "pwduser"
}

conn = psycopg2.connect(**DB_CONFIG)

from compute_metric import compute_metric

k=1

colonnes = ["subject","object"]

# create the file form train and test
from get_table_names import get_table_names
from create_compatibility_dict import create_compatibility_dict

#cf create_file_incompatibility_fb.py

train_file = "fb15k-237_modified/train.txt"
test_file = "fb15k-237_modified/test.txt"
rule_file = "fb15k-237_modified/rules.txt"
mln_rule_file = "fb15k-237_modified/MLN_rule.txt"
output_file = "fb15k-237_modified/compatibility_relations.txt"

all_rules = define_all_rules(rule_file,colonnes)

table_names = get_table_names(mln_rule_file,train_file) #All the relations in fb15k-237

print("table names done")

compat_dict = create_compatibility_dict(table_names,train_file,test_file) #TODO modify


for i in range(2):
    print("in the loop:  ", i)
    for both_rule in all_rules:
        rule = both_rule[0]

        head = rule[0]
        tail = rule[1]

        predicates = [elem for elem in tail]

        p1_tot = compute_p1_tot(conn,predicates)
        p1_contradict, rel, rel_contr, nb_contradicted = compute_p1_contradict(conn,predicates,head,table_names,compat_dict)
        p1 = 0
        if p1_tot != 0:
            p1 = p1_contradict / p1_tot
        
        if p1 >= 1:
            print(f"p>=1 here :  {rel}   {rel_contr}   {nb_contradicted}   {p1_tot}\n")
            if p1_tot < nb_contradicted * (3-i): #if the two relations are probably compatible
                if rel_contr not in compat_dict[rel]:
                    compat_dict[rel].append(rel_contr)
                if rel not in compat_dict[rel_contr]:
                    compat_dict[rel_contr].append(rel)

with open(output_file, "w") as g:
    for elem in compat_dict:
        g.write(elem + " : " + "\t".join(compat_dict[elem]) + "\n")

conn.close()