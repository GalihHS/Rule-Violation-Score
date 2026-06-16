#Goal : take all the files in a folder and change all the "." and "/" by "_" except if it is at the end of a line (before a \n)

import os

folder_name = "fb15k-237/"
folder_name_modified = "fb15k-237_modified/"
for filename in os.listdir(folder_name):
    file_path = os.path.join(folder_name, filename)
    file_path_modified = os.path.join(folder_name_modified, filename)
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    modified_lines = []
    for line in lines:
        #first replace all "./" with "__" (2 underscores)
        line = line.replace("./", "__")
        #then replace all "/" with "_"
        line = line.replace("/", "_")
        modified_lines.append(line)

    with open(file_path_modified, "w", encoding="utf-8") as f:
        f.writelines(modified_lines)

