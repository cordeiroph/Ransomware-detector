from ransomware.models.ransomware_detector import RansomwareDetector
from utils.data_clean_util import clean_output_windows
from utils.main import main
from entropy.calculate_entropy import entropy_live
from pathlib import Path
import os

# WARNING THIS FOLDER WILL BE ENCRYPTED BY THE RANSOMWARE
RANSOMWARE_FOLDER_PATH = "MY_DRIVE:/THE_FOLDER_I_WANT_ENCRYPTED/"
FILE_PATH = "C:/"

LOG_EVENT_FILE_PATH = os.path.abspath("../data/logs/ransomware/event.log")
LOG_DETECTOR_FILE_PATH = os.path.abspath("../data/logs/ransomware/detector.log")
MAX_BYTES = 10000

# Create directories if not exist
directory = os.path.dirname(LOG_EVENT_FILE_PATH)
Path(directory).mkdir(parents=True, exist_ok=True)
directory = os.path.dirname(LOG_DETECTOR_FILE_PATH)
Path(directory).mkdir(parents=True, exist_ok=True)

detector = RansomwareDetector(LOG_DETECTOR_FILE_PATH)

# Run from file
main(event_listener={'run': True, 'from_file': True, 'file_path': FILE_PATH,
                     'log_file': 'data/logs/ransomware/ransomware_type2.txt', 'detector': detector,
                     'clean_func': clean_output_windows, "OS": "WIN", "entropy": entropy_live,
                     "entropy_params": {"bits_per_symbol": 8, "use_bits": 8, "max_bytes": MAX_BYTES, "encrypted": True,
                                        "verbose": False, "save": True}})

# Run encryption and listener (Live detection)
main(ransomware={'run': True, 'decrypt': False, 'encrypt_type': 1, 'start_delay_sec': 2, 'dir': RANSOMWARE_FOLDER_PATH},
     event_listener={'run': True, 'from_file': False, 'file_path': FILE_PATH, 'log_file': LOG_EVENT_FILE_PATH,
                     'log_file_analyse': LOG_DETECTOR_FILE_PATH, 'detector': detector,
                     'clean_func': clean_output_windows, "OS": "WIN", "entropy": entropy_live,
                     "entropy_params": {"bits_per_symbol": 8, "use_bits": 8, "max_bytes": MAX_BYTES, "encrypted": True,
                                        "verbose": False, "save": True}})

# Run manual events and listener (Live detection)
main(event_listener={'run': True, 'from_file': False, 'file_path': FILE_PATH, 'log_file': LOG_EVENT_FILE_PATH,
                     'log_file_analyse': LOG_DETECTOR_FILE_PATH, 'detector': detector,
                     'clean_func': clean_output_windows, "OS": "WIN", "entropy": entropy_live,
                     "entropy_params": {"bits_per_symbol": 8, "use_bits": 8, "max_bytes": MAX_BYTES, "encrypted": True,
                                        "verbose": False, "save": True}})

# Decrypt
main(ransomware={"run": True, "decrypt": False, "encrypt_type": 2, "start_delay_sec": 1, "dir": RANSOMWARE_FOLDER_PATH})
