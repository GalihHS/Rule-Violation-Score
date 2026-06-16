from compute_request.compute_p2_tot import compute_p2_tot

def compute_p2_contradict(conn,predicates,head,table_names,model_name,k,set_table_names):

    #call compute_p2_tot on the correct predicate list

    res = 0

    for relation in table_names:
        if relation == head[0]: #suppose compatibility with itself
            continue
        if relation in set_table_names[head[0]]: #suppose compatibility, so we don't add the predicate and we don't call compute_p2_tot
            continue

        predicate_to_add = [relation,head[1],head[2]] #suppose incompatibility
        predicates.append(predicate_to_add)

        val1 = compute_p2_tot(conn,predicates,model_name,k)
        res += val1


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

            overcounts = compute_p2_tot(conn,predicates,model_name,k)
            res2 += overcounts

            predicates.pop()
            predicates.pop()
    res -= res2
    """

    return res
