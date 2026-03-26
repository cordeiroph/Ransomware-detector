### Calculate the entropy files from a folder

The entropy.py file contains the entropy calculation functions and the entropy_test function that calculate the files entropy in a directory


```python
# Path to the directory
path = "c:\\Users\\test\\Desktop"
# Log file where the results will be saved
log_path = "c:\\Users\\test\\Documents\\entropy_log.csv"
# Entropy function
entropy_func = entropy.base_entropy_with_limit
# Entropy function parameters
entropy_param={'limit':2048}

# Calculate the file entropy of directory 
entropy.entropy_test(path, log_path, entropy_func, entropy_param)

```

### IO Events analyse and Ramsonware Script Activation

The main.py contains the main function that is responsible to execute the ransomware script, start listem for the IO events and perform the ransomware detection over the IO events

The main function receives two optional dictionaries, one that will have the parameters to run the ransomware and another that will run the capture of IO events and run the ransomware detection

#### ransonware dictironary model
```python
{ 
  #Define if the ransomware script should be executed
  'run':(True, False),
  # Define if the operation is a encryption or decryption
  'decrypt': (True, False),
  # Define the type of encryption 1 - change de file 2 - delete and create a file
  'encrypt_type': (1,2),
  # Add a delay before run the ransomware script
  'start_delay_sec': int,
  # Directory to be encrypted or decrypted
  'dir': str
}
```

#### event_listener dictionary model

```python
{
  # Turn on or off the ransomware detector and IO event listener 
  'run':(True, False),
  # Read the events from a file (True) or from real time (False)
  'from_file':(True, False), 
  # File Path for the file events (necessary if reading the events from a file)
  'file_path':str, 
  # Log File Path to record the IO events.
  # This file can be used on from_file 
  'log_file':str,
  # Detector instance ir can be refish() or RansomwareDetector()
  'detector':detector, 
  # Function to treat the IO Events. Possible values  data_clean_util.clean_output_windows or data_clean_util.clean_output
  'clean_func':function,
  # OS type. possible values WIN or MAC
  "OS": "WIN",
  # entropy function
  "entropy":base_entropy,
  # entropy function parameters
  "entropy_params":{}
 }
```



#### Sample to run the ransomware on live detection

```python

from ransomware.models.ransomware_detector import RansomwareDetector
from utils.data_clean_util import clean_output_windows
from utils.main import main
from entropy.calculate_entropy import base_entropy_with_limit, base_entropy

file_path_ransomware = "C:\\Users\\test\\Desktop\\test"
file_path = "C:\\Users\\test\\Desktop"

detector = RansomwareDetector()

main(ransomware={'run': True, 'decrypt': False, 'encrypt_type': 2, 'start_delay_sec': 5, 'dir': file_path_ransomware},
     event_listener={'run': True, 'from_file': False, 'file_path': file_path, 'log_file': 'log_file_transfer_files.txt',
                     'detector': detector, 'clean_func': clean_output_windows, "OS": "WIN", "entropy": base_entropy,
                     "entropy_params": {}})


```

####  Sample to run the encryption and decryption ransomware

```python
from utils.main import main

file_path_ransomware = "C:\\Users\\test\\Desktop\\test"

# Encryption
main(ransomware={'run': True, 'decrypt': False, 'encrypt_type': 2, 'start_delay_sec': 0, 'dir': file_path_ransomware})

# Decryption
main(ransomware={'run': True, 'decrypt': True, 'start_delay_sec': 0, 'dir': file_path_ransomware})

```

#### Sample to run to capture IO Events and Live Analyse

```python

from ransomware.models.ransomware_detector import RansomwareDetector
from utils.data_clean_util import clean_output_windows
from utils.main import main
from entropy.calculate_entropy import base_entropy_with_limit, base_entropy

file_path_ransomware = "C:\\Users\\test\\Desktop\\test"
file_path = "C:\\Users\\test\\Desktop"

detector = RansomwareDetector()

main(event_listener={'run': True, 'from_file': False, 'file_path': file_path, 'log_file': 'log_io_events.txt',
                     'detector': detector, 'clean_func': clean_output_windows, "OS": "WIN", "entropy": base_entropy,
                     "entropy_params": {}})


```

#### Sample to read IO Events from a file and Analyse

```python

from ransomware.models.ransomware_detector import RansomwareDetector
from utils.data_clean_util import clean_output_windows
from utils.main import main
from entropy.calculate_entropy import base_entropy_with_limit, base_entropy

file_path_ransomware = "C:\\Users\\test\\Desktop\\test"
file_path = "C:\\Users\\test\\Desktop\\log_io_events.txt"

detector = RansomwareDetector()

main(event_listener={'run': True, 'from_file': True, 'file_path': file_path, 'log_file': 'logs.txt',
                     'detector': detector, 'clean_func': clean_output_windows, "OS": "WIN", "entropy": base_entropy,
                     "entropy_params": {}})


```


