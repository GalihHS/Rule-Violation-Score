
def create_request(predicates):
    #list of conjunction of predicates : [["sister",(0,"subject"),(1,"object")],["mother",(1,"subject"),(2,"object")]]


    request1_select = "SELECT COUNT(*) "
    request1_from = "FROM "
    request1_where = "WHERE "

    tables = ["t"+str(i) for i in range(len(predicates))]

    all_variables = []
    for predicat in predicates:
        for elem in predicat:
            if isinstance(elem, str) :
                continue
            if elem[0] not in all_variables:
                all_variables.append(elem[0])

    nb_variables = len(all_variables)

    variables_representation = {} #dictionary
    for i in range(nb_variables):
       variables_representation[i] = []


    # ------


    request1_from += predicates[0][0] + " t0 "
    for elem in predicates[0][1:]:
        variables_representation[elem[0]].append(("t0",elem[1]))

    join_string = ""
    for i in range(1,len(predicates)) :
        join_string += "JOIN " + predicates[i][0] + " " + tables[i] + " ON "
        
        need_join = False

        for elem in predicates[i][1:]:
            if len(variables_representation[elem[0]]) != 0:
                table_old,column_old = variables_representation[elem[0]][-1]
                column_new = elem[1]
                bonus = ""
                if not need_join:
                    need_join = True
                else:
                   bonus += "AND "
                   
                join_string += bonus + table_old + "." + column_old + " = " + tables[i] + "." + column_new + " "
            
            variables_representation[elem[0]].append((tables[i],elem[1])) 
            # {0: [('t0', 'subject'), ('t2', 'subject')], 
            # 1: [('t0', 'object'), ('t1', 'subject')], 
            # 2: [('t1', 'object')]}

        
        if not need_join:
           join_string = ", " + predicates[i][0] + " " + tables[i] + " "

    request1_from += join_string


    for i in range(len(predicates)) :
        request1_where += tables[i] + ".model IS NULL AND "

    # col1 <> col2 AND col1 <> col3 AND col2 <> col3

    for i in range(nb_variables) :
        for j in range(i+1,nb_variables) :
            table_i, column_i = variables_representation[i][0] #take arbitrary the first one
            table_j, column_j = variables_representation[j][0] #take arbitrary the first one
            request1_where += table_i + "." + column_i + " <> " + table_j + "." + column_j
            if i != nb_variables - 2 or j != nb_variables - 1 :
                request1_where += " AND "

    request1_where += ";"

    request = request1_select + request1_from + request1_where

    return request



def compute_p1_tot(conn,predicates):

    request = create_request(predicates)
    
    cur = conn.cursor()
    cur.execute(request)
    result = cur.fetchone()
    p1_tot = result[0]
    cur.close()
    
    return(p1_tot)

