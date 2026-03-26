import pandas as pd
from data_clean_util import convert_filetime
import ast
import re

old_file_path = "../data/logs/ransomware/event.log"
clean_file_path = "../data/logs/ransomware/event.csv"

df = pd.DataFrame(columns=["Time", "Action", "File Location", "Bytes Changed", "File Creation Time", "Entropy",
                           "Calculation Time"])

file_actions = ["Created", "Deleted", "Modified", "Renamed old name", "Renamed new name"]

with open(old_file_path, "r") as file:
    for line in file:
        if not line.isspace():
            temp = re.search(r"datetime.datetime(\((\d+)(,\s*\d+)*\))", line)
            temp_1 = temp.group(1)
            temp_1 = temp_1.replace("(", "")
            temp_1 = temp_1.replace(")", "")
            temp_1_array = temp_1.split(',')
            time = "'" + temp_1_array[0] + f"-{int(temp_1_array[1]):02}" + f"-{int(temp_1_array[2]):02}" + \
                   f" {int(temp_1_array[3]):02}" + f":{int(temp_1_array[4]):02}" + f":{int(temp_1_array[5]):02}." + \
                   temp_1_array[6].replace(" ", "") + "'"
            line = line.replace(temp.group(0), time)
            line_array = ast.literal_eval(line)
            df = df.append({"Time": line_array[2],
                            "Action": file_actions[int(line_array[0]) - 1],
                            "File Location": line_array[1],
                            "Bytes Changed": line_array[3],
                            "File Creation Time": convert_filetime(line_array[4]),
                            "Entropy": line_array[5],
                            "Calculation Time": line_array[6]},
                           ignore_index=True)

df.to_csv(clean_file_path, index=False)
