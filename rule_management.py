

def extract_rules(path):
    all_representation_rules = []
    with open(path, "r") as f:
        for line in f:
            all_representation_rules.append(line.strip())
    return all_representation_rules


def split_a_predicate(predicate): #sister(X,Y) --> [sister,X,Y]
    for ch in "(),":
        predicate = predicate.replace(ch, " ")
    return predicate.split()


def modify_one_rule(rule_representation, colonnes):
    elems = rule_representation.split() #[aunt(X,Z),:-,sister(X,Y),mother(Y,Z)]
    tail = []
    all_variables = []
    if elems[1] == ":-":
        
        for predicate in elems[2:]:
            tail_predicate = split_a_predicate(predicate)
            tail.append(tail_predicate) #[sister,X,Y]
            for elem in tail_predicate[1:]:
                if elem not in all_variables: #elem : X
                    all_variables.append(elem)
        
        head = split_a_predicate(elems[0]) #[aunt,X,Z]
        for elem in head[1:]:
            if elem not in all_variables: #elem : X
                all_variables.append(elem)

    final_head = [head[0]]
    c = 0
    for elem in head[1:]:
        final_head.append((all_variables.index(elem),colonnes[c])) #nbr of var in the list of all var
        c += 1

    final_tail = []
    for predicate in tail:
        tail_pred_to_add = [predicate[0]]
        c = 0
        for elem in predicate[1:]:
            tail_pred_to_add.append((all_variables.index(elem),colonnes[c]))
            c += 1
        final_tail.append(tail_pred_to_add)


    final_rule = (final_head,final_tail)
    return final_rule


#rule_1_representation = "aunt(X,Z) :- sister(X,Y), mother(Y,Z)."
#rule_1 = (["aunt",(0,"subject"),(2,"object")],[["sister",(0,"subject"),(1,"object")],["mother",(1,"subject"),(2,"object")]])


def define_all_rules(path,colonnes):
    all_final_rules = []
    all_representation_rules = extract_rules(path)
    for rule_repres in all_representation_rules:
        all_final_rules.append((modify_one_rule(rule_repres[:-1],colonnes),rule_repres[:-1]))

    return all_final_rules