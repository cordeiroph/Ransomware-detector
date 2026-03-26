from entropy import calculate_entropy
from utils.main import main

# WORK FLOW
# 1. Check all files entropy in the folder
# 2. Encrypt all files in the folder
# 3. Check all files entropy in the folder
# 4. Decrypt all files in the folder

# Folder of files to process
file_path = "../data/training_4"
# The file to write logs to
csv_path = "../data/logs/my_folder/training_4_log_10kb.csv"
# The amount of bytes to read in per file. Set to -1 for no limit
max_bytes = 10000

calculate_entropy.entropy_test_df(path=file_path, csv_path=csv_path, entropy_func=calculate_entropy.all_entropy,
                                  entropy_param={"bits_per_symbol": 8, "use_bits": 8, "max_bytes": max_bytes,
                                                 "encrypted": False, "verbose": False, "save": True})
main(ransomware={"run": True, "decrypt": False, "encrypt_type": 2, "start_delay_sec": 1, "dir": file_path})
calculate_entropy.entropy_test_df(path=file_path, csv_path=csv_path, entropy_func=calculate_entropy.all_entropy,
                                  entropy_param={"bits_per_symbol": 8, "use_bits": 8, "max_bytes": max_bytes,
                                                 "encrypted": True, "verbose": False, "save": True})
main(ransomware={"run": True, "decrypt": True, "encrypt_type": 2, "start_delay_sec": 1, "dir": file_path})
