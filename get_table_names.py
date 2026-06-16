import sys
def get_table_names(rule_file_path,train_file_path):

    relations = []
    with open(rule_file_path, "r") as f:
        for line in f:
            parts = line.strip().split("\t")
            if len(parts) >= 3:
                for relation in parts[1:]:
                    if relation[-2:] == "_v":
                        real_relation = relation[:-2]
                    else:
                        real_relation = relation
                    if real_relation not in relations:
                        relations.append(real_relation)

    with open(train_file_path, "r") as f:
        for line in f:
            parts = line.strip().split("\t")
            if len(parts) >= 3:
                relation = parts[1]
                if relation not in relations:
                    relations.append(relation)
    #put them in alphabetical order
    relations.sort()

    return relations