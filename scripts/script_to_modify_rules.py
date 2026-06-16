input_file = "fb15k-237/MLN_rule.txt"
output_file = "fb15k-237/rules.txt"

"""
initial format:
1.0	/american_football/football_team/current_roster./sports/sports_team_roster/position	/american_football/football_team/current_roster./sports/sports_team_roster/position	/american_football/football_team/current_roster./sports/sports_team_roster/position
1.0	/american_football/football_team/current_roster./sports/sports_team_roster/position	/sports/sports_position/players./sports/sports_team_roster/position_v	/sports/sports_position/players./sports/sports_team_roster/position_v

desired format:
father(X,Z) :- husband(X,Y), mother(Y,Z).
father(X,Z) :- husband(X,Y), son(Z,Y).
father(X,Z) :- husband(X,Y), daughter(Z,Y).
"""

with open(input_file, "r") as f:
    lines = f.readlines()

with open(output_file, "w") as f:
    for line in lines:
        # Process each line to convert it to the desired format
        parts = line.strip().split("\t")
        n = len(parts)-2 # Number of predicates in the body of the rule
        line_to_add = ""
        tail_to_add = ""
        
        if parts[2][-2:] == "_v":
            tail_to_add += parts[2][:-2] + "(Y,X)"
        else:
            tail_to_add += parts[2] + "(X,Y)"

        if n == 1:
            line_to_add += parts[1] + "(X,Y) :- " + tail_to_add + ".\n"
            
        if n == 2:
            line_to_add += parts[1] + "(X,Z) :- " + tail_to_add + ", "
            if parts[3][-2:] == "_v":
                line_to_add += parts[3][:-2] + "(Z,Y)"
            else:
                line_to_add += parts[3] + "(Y,Z)"
            line_to_add += ".\n"

        f.write(line_to_add)

