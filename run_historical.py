from ransomware.models.ransomware_detector import RansomwareDetector
from utils.data_clean_util import clean_output_windows
from utils.main import main
import entropy

#TODO NOT WORKING

#File Path to be Read 
FILE_PATH = "../data/logs/ransomware/test.txt"


#FULL PATH REQUIRED 

# Detector Log (Log to be analyse after detecting if found)
LOG_ANALYSE_FILE_PATH = "C:/Users/Pedro.Cordeiro/Documents/workspace/ransomware/data/logs/ransomware/test_analyse.txt"
# Total butes to be read from file
max_bytes = 10000

#Filetime convert link
#https://www.epochconverter.com/ldap
HISTORICAL_TIME = data_clean_util.convert_filetime(132732506367594000)

detector = RansomwareDetector(LOG_ANALYSE_FILE_PATH, historical)



## Run from file 
main(event_listener={'run':True, 'from_file':True, 'file_path':FILE_PATH, 'detector':detector, 'clean_func':clean_output_windows, 'log_file_analyse':LOG_ANALYSE_FILE_PATH, 
	"OS": "WIN", "entropy":entropy.entropy_compression, "entropy_params":{"bits_per_symbol": 8, "use_bits": 8, "max_bytes": max_bytes, "encrypted": True, "verbose": False, "save": True}})


