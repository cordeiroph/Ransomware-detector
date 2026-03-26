from ransomware.models.ransomware_detector import RansomwareDetector
from utils.data_clean_util import clean_output_windows
from utils.main import main
from pathlib import Path
import entropy.calculate_entropy as entropy
import argparse
import os

# Default values
FILE_PATH = "C:\\"
LOGS = True
LOG_EVENT_FILE_PATH = os.path.abspath("data/logs/ransomware/event.log")
LOG_DETECTOR_FILE_PATH = os.path.abspath("data/logs/ransomware/detector.log")
MAX_BYTES = 10000
ENTROPY_CACHE_THRESHOLD = 10

parser = argparse.ArgumentParser(description="Process some integers.")

parser.add_argument("-w", "--watcher",
                    help="File Path to be watched [FULL PATH REQUIRED] \n example: --watcher \'c:/Users/sample/\'",
                    default=FILE_PATH)
parser.add_argument("-le", "--logE",
                    help="Event Log [FULL PATH REQUIRED] \n example: --logE \'c:/Users/sample/event.log\'")
parser.add_argument("-ld", "--logD",
                    help="Detector Log [FULL PATH REQUIRED] \n example: --logD \'c:/Users/sample/detector.log\'")
parser.add_argument("-b", "--bytes",
                    help="Maximum bytes used to calculate the file\'s entropy \n default 10000 or 10kb \n example: "
                         "--bytes 10000",
                    default=MAX_BYTES)
parser.add_argument("-e", "--exclude", nargs='+',
                    help="Exclude folder to be watched\n example: -e \'c:/Users\' \'c:/windows\'")
parser.add_argument("-c", "--cache",
                    help="Entropy cache threshold value in seconds \n default 10 seconds \n example: "
                         "--cache 10",
                    default=ENTROPY_CACHE_THRESHOLD)

args = parser.parse_args()

print(args.exclude)

if args.exclude is None:
    args.exclude = []

if LOGS:
    args.logE = LOG_EVENT_FILE_PATH
    args.logD = LOG_DETECTOR_FILE_PATH

# Create directories if not exist
if args.logE is not None:
    directory = os.path.dirname(args.logE)
    Path(directory).mkdir(parents=True, exist_ok=True)
    args.exclude.append(os.path.normpath(args.logE).lower())

if args.logD is not None:
    directory = os.path.dirname(args.logD)
    Path(directory).mkdir(parents=True, exist_ok=True)
    args.exclude.append(os.path.normpath(args.logD).lower())

detector = RansomwareDetector(args.logD)

args.exclude = list(map(lambda x: os.path.normpath(x).lower(), args.exclude))

main(event_listener={"run": True, "from_file": False, "file_path": args.watcher, "log_file": args.logE,
                     "log_file_analyse": args.logD, "detector": detector, "clean_func": clean_output_windows,
                     "OS": "WIN", "entropy": entropy.entropy_live, "exception_folder": args.exclude,
                     "entropy_params": {"bits_per_symbol": 8, "use_bits": 8, "max_bytes": int(args.bytes),
                                        "encrypted": True, "verbose": False, "save": True, "cache_threshold_period":int(args.cache)}})
