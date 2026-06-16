"""
get all relations from a file in this format :

1.0	_tv_tv_program_country_of_origin	_base_biblioness_bibs_location_state	_organization_organization_headquarters__location_mailing_address_country
1.0	_tv_tv_program_genre	_award_award_winning_work_awards_won__award_award_honor_honored_for_v
1.0	_tv_tv_program_genre	_tv_tv_program_genre	_tv_tv_program_genre
"""
import sys
input_file = "fb15k-237_modified/MLN_rule.txt"

relations = []
with open(input_file, "r") as f:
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

#put them in alphabetical order
relations.sort()

# Print all unique relations
for relation in relations:
    print(relation)