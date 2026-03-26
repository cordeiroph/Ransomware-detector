from entropy import calculate_entropy

file_path = "../output-small-delete.txt"
# file_path = "data/output2.txt"
# file_path = "data/ransomware_log.txt"  # 20 mins of data
# file_path = "data/normal_log.txt"  # 2 mins of data

# The log file set on event_listener save the system event output, it can be reused to run the ransomware detection
# from file

# Run From File
# main(event_listener={'run':True, 'from_file':True, 'file_path':file_path, 'log_file':'log_file2.txt'}):w


# Run encryption Only 
# main(ransomware={'run':True, 'decrypt': False, 'encrypt_type': 1, 'start_delay_sec':1,
# 'dir':'/Users/pedrocordeiro/Desktop/test/largefiles'})


# Run decryption Only 
# main(ransomware={'run':True, 'decrypt': True, 'encrypt_type': 1, 'start_delay_sec':1,
# 'dir':'/Users/pedrocordeiro/Desktop/test/largefiles'})

# Run encryption and listener (Live detection) 
# main(ransomware={'run':True, 'decrypt': False, 'encrypt_type': 1,
# 'start_delay_sec':5, 'dir':'/Users/pedrocordeiro/Desktop/test/smallfiles'}, event_listener={'run':True,
# 'from_file':False, 'file_path':file_path, 'log_file':'log_file3.txt'})


# Revert Live Detection 
# main(ransomware={'run': True, 'decrypt': True, 'encrypt_type': 1, 'start_delay_sec': 1,
# 'dir': '/Users/pedrocordeiro/Desktop/test/smallfiles'})


# -------------------------------- WIN TEST ------------------------------------


from ransomware.models.ransomware_detector import RansomwareDetector
from utils.main import main

file_path_ransomware = "data/test_2"
file_path = "C:\\Users\\pedro.cordeiro\\Desktop"

detector = RansomwareDetector()

# Run from file 
# main(event_listener={'run':True, 'from_file':True, 'file_path':file_path, 'log_file':'log_file_transfer_files.txt', 'detector':detector, 'clean_func':clean_output_windows, "OS": "WIN", "entropy":base_entropy, "entropy_params":{}})

# Run encryption and listener (Live detection) 
# main(ransomware={'run':True, 'decrypt': False, 'encrypt_type': 2, 'start_delay_sec':5, 'dir':file_path_ransomware},
#    event_listener={'run':True, 'from_file':False, 'file_path':file_path, 'log_file':'log_file_transfer_files.txt', 'detector':detector, 'clean_func':clean_output_windows, "OS": "WIN", "entropy":base_entropy, "entropy_params":{}})


# ENTROPY TEST

# entropy.entropy_test("data/test", "data/logs/markov/entropy_log_7z.csv", entropy.markov_entropy, {'bits_per_symbol':8, 'use_bits':8, 'verbose':True})
# entropy.entropy_test("data/csv", "data/logs/markov/entropy_log_csv.csv", entropy.markov_entropy, {})
# entropy.entropy_test("data/docx", "data/logs/markov/entropy_log_docx.csv", entropy.markov_entropy, {})
# entropy.entropy_test("data/pdf", "data/logs/markov/entropy_log_pdf.csv", entropy.markov_entropy, {})
# entropy.entropy_test("data/pptx", "data/logs/markov/entropy_log_pptx.csv", entropy.markov_entropy, {})
# entropy.entropy_test("data/xlsx", "data/logs/markov/entropy_log_xlsx.csv", entropy.markov_entropy, {})

# entropy.entropy_test(file_path_ransomware, "entropy_log.csv", entropy.markov_entropy, {'bits_per_symbol':8,
# 'use_bits':8, 'verbose':True})
calculate_entropy.entropy_test("data/test_2", "data/logs/markov/entropy_log_7z.csv", calculate_entropy.all_entropy,
                               {"bits_per_symbol": 8, "use_bits": 8, "verbose": True, "save": True, "encrypted": "False"})
main(ransomware={"run": True, "decrypt": False, "encrypt_type": 2, "start_delay_sec": 1, "dir": file_path_ransomware})
calculate_entropy.entropy_test("data/test_2", "data/logs/markov/entropy_log_7z.csv", calculate_entropy.all_entropy,
                               {"bits_per_symbol": 8, "use_bits": 8, "verbose": True, "save": True, "encrypted": "True"})
main(ransomware={"run": True, "decrypt": True, "encrypt_type": 2, "start_delay_sec": 1, "dir": file_path_ransomware})

# entropy.entropy_test(file_path_ransomware, "entropy_log_after_ransomware.csv", entropy.base_entropy, {})07

# Collet Dataset
# Entropy Analyse per file
# Generate Log events
