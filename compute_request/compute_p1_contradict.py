from compute_request.compute_p1_tot import compute_p1_tot

def compute_p1_contradict(conn,predicates,head,table_names,set_table_names):

    #call compute_p1_tot on the correct predicate list

    res = 0
    rel_max = ""
    max_res = 0

    for relation in table_names:
        if relation == head[0]:
            continue
        if relation in set_table_names[head[0]]: #suppose compatibility
            continue

        predicate_to_add = [relation,head[1],head[2]] #suppose incompatibility
        predicates.append(predicate_to_add)

        p1_tot_contradict = compute_p1_tot(conn,predicates)
        res += p1_tot_contradict

        if max_res < p1_tot_contradict:
            max_res = p1_tot_contradict
            rel_max = relation


        predicates.pop()
    
    """
    res2 = 0
    already_taken_r1 = []
    for relation_1 in table_names:
        already_taken_r1.append(relation_1)
        if relation_1 == head[0]:
            continue
        if relation_1 in set_table_names[head[0]]: #suppose compatibility
            continue
        for relation_2 in table_names:
            if relation_2 in already_taken_r1:
                continue
            if relation_2 == head[0]:
                continue
            if relation_2 in set_table_names[head[0]]: #suppose compatibility
                continue

            predicate_to_add = [relation_1,head[1],head[2]] #suppose incompatibility
            predicates.append(predicate_to_add)
            predicate_to_add = [relation_2,head[1],head[2]] #suppose incompatibility
            predicates.append(predicate_to_add)

            overcounts = compute_p1_tot(conn,predicates)
            res2 += overcounts

            predicates.pop()
            predicates.pop()    
    res -= res2
    """

    return res, head[0], rel_max, max_res
