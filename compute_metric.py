
from compute_request.compute_p1_tot import compute_p1_tot 
from compute_request.compute_p1_contradict import compute_p1_contradict
from compute_request.compute_p2_tot import compute_p2_tot
from compute_request.compute_p2_contradict import compute_p2_contradict

def compute_metric(conn,model_name,k,rule,table_names,set_table_names):

    #rule = (["aunt",(0,"subject"),(2,"object")],[["sister",(0,"subject"),(1,"object")],["mother",(1,"subject"),(2,"object")]])

    #rule = (["wife",(1,"subject"),(0,"object")],[["husband",(0,"subject"),(1,"object")]])
    #rule = (["aunt",(0,"subject"),(3,"object")],[["sister",(0,"subject"),(1,"object")],["brother",(1,"subject"),(2,"object")],["mother",(2,"subject"),(3,"object")]])
    #rule = (["aunt",(0,"subject"),(2,"object")],[["sister",(0,"subject"),(1,"object")],["mother",(1,"subject"),(2,"object")],["features",(2,"nodeid"),(2,"pewpewpew")]])

    # aunt(x1,x3) <- sister(x1,x2), mother(x2,x3)     in the form : [head, tail], and every predicate is : [table, (var_id,column),(var_id,column)]


    head = rule[0]
    tail = rule[1]

    predicates = [elem for elem in tail]



    p1_tot = compute_p1_tot(conn,[head]+predicates)
    p1_contradict, rel, rel_contr, nb_contradicted = compute_p1_contradict(conn,predicates,head,table_names,set_table_names)
    p1 = 0
    if p1_tot + p1_contradict != 0:
        p1 = p1_contradict / (p1_tot + p1_contradict)
    else:
        return (None, None, [None,None], p1_tot+p1_contradict)
    
    #if p1 > 0.5:
    #    print(f"d>0.5 here :  {rel}   {rel_contr}   {nb_contradicted}   {p1_tot}   {p1_contradict}   {p1}")

    p2_positiv = compute_p2_tot(conn,[head]+predicates,model_name,k)
    p2_contradict = compute_p2_contradict(conn,predicates,head,table_names,model_name,k,set_table_names)    #Plus que la condition de x1 != x2 != x3 != x4... (variables différentes)
    p2 = 0
    if p2_positiv + p2_contradict != 0:
        p2 = p2_contradict / (p2_positiv + p2_contradict)
    else:
        return (None, None, [p1,None], p1_tot+p1_contradict)
    

    if p1 != 0:
        return (p2/p1, True, [p1,p2], p2_positiv + p2_contradict) #soft rule, return metric
    else:
        return ((p2_contradict), False, [p1,p2], p2_positiv + p2_contradict) #hard rule
    

    #print(f"p1 : {p1_contradict} / {p1_tot}  =  {p1}")
    #print(f"p2 : {p2_contradict} / {p2_positiv}  =  {p2}")
    #print("metric : ", metric)




    #petite soeur
    #Pour l'instant, seulement sans les features. On verra dans un deuxième temps pour les features et pour les prédicats non binaires comme là. 
    # (peut peut-être le faire séparément ?)