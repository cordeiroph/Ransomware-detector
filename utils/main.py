from ransomware.malware.custom_ransomware import ransomware
from utils.service import run_command
import time
import threading
from utils import win_dir_monitor


def run_ransomware(ran):
    time.sleep(ran['start_delay_sec'])
    ransomware(ran['dir'], ran['decrypt'], ran['encrypt_type'])


def process_event(event, params):
    message_block = params['clean_func'](event)
    params['detector'].validate_event(message_block)
    if(params.get('log_file', None) is None):
        return
    with open(params['log_file'], "a+") as file:
        file.write("\n")
        file.write(str(event))


def run_event_listener(event_listener):
    if event_listener['from_file']:
        with open(event_listener['file_path'], encoding="UTF=8") as file:
            # lines = file.readlines()
            for line in file:
                process_event(line, event_listener)
    else:
        if (event_listener["OS"] == "WIN"):
            win_dir_monitor.read_events(process_event, event_listener)
        elif (event_listener["OS"] == "MAC"):
            run_command("fs_usage -w -f filesys", process_event, event_listener)


def main(ransomware={'run': False, 'decrypt': True, 'encrypt_type': 1, 'start_delay_sec': 1, 'dir': None},
         event_listener={'run': False, 'from_file': True, 'file_path': None, 'log_file': "log_file.txt", "OS": "WIN"}):
    threads = []

    if event_listener['run']:
        listerner_thread = threading.Thread(target=run_event_listener, args=(event_listener,))
        threads.append(listerner_thread)
    if ransomware['run']:
        ransomware_thread = threading.Thread(target=run_ransomware, args=(ransomware,), daemon=True)
        threads.append(ransomware_thread)
    for index, thread in enumerate(threads):
        thread.start()

    for index, thread in enumerate(threads):
        print("Main    : before joining thread %d.", index)
        thread.join()
        print("Main    : thread %d done", index)
