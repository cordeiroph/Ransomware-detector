from datetime import datetime
import pathlib


class RansomwareDetector:
    # Entropy value that defines if a file is encrypted or compressed | Value 0-8
    ENTROPY_THRESHOLD_DEFAULT = 5
    ENTROPY_THRESHOLD_LIST = {'.7z': 5.0, '.csv': 4.5, '.docx': 4.5, '.pdf': 5.0, '.pptx': 4.5, '.xlsx': 4.5,
                              '.cpp': 5.0, '.h': 5.0, '.html': 5.0, '.java': 5.0, '.py': 5.0, '.pyc': 5.0, '.res': 5.0,
                              '.gif': 999, '.jpeg': 5.0, '.jpg': 5.0, '.png': 5.0}

    # Value that defines if a file is new | Value in seconds
    CREATION_THRESHOLD = 10  # seconds ago 
    # New Files Risk Events 
    NEW_FILE_RISK_EVENTS = {}
    NEW_FILE_THRESHOLD_PERIOD = 10  # second ago
    NEW_FILE_THRESHOLD_EVENTS = 3
    # Change Files Risk Events 
    CHANGE_FILE_RISK_EVENTS = {}
    CHANGE_FILE_THRESHOLD_PERIOD = 10  # second ago
    CHANGE_FILE_THRESHOLD_EVENTS = 10
    # DELETE Files Risk Events 
    DELETE_FILE_RISK_EVENTS = {}
    DELETE_FILE_THRESHOLD_PERIOD = 10  # second ago
    DELETE_FILE_THRESHOLD_EVENTS = 3

    LOG_EVENT_PATH = None

    def __init__(self, log_path=None):
        self.LOG_EVENT_PATH = log_path

    def calc_dif_time(self, time, event_time):
        dif_time = event_time - time
        return dif_time.total_seconds()

    def is_new_file(self, creation_date, event_time):
        if self.calc_dif_time(creation_date, event_time) > self.CREATION_THRESHOLD:
            return False
        return True

    def get_entropy_threshold(self, path):
        file_type = pathlib.Path(path).suffix
        return self.ENTROPY_THRESHOLD_LIST.get(file_type, self.ENTROPY_THRESHOLD_DEFAULT)

    def validate_write_event(self, event):
        entropy = event['entropy']
        if entropy < self.get_entropy_threshold(event['path']):
            return False

        if self.is_new_file(event['creationTime'], event['time']):
            self.NEW_FILE_RISK_EVENTS[event['path']] = max(
                [event['time'], self.NEW_FILE_RISK_EVENTS.get(event['path'], datetime(1900, 1, 1))])
            return False

        event_time = max(
            [event['time'], self.CHANGE_FILE_RISK_EVENTS.get(event['path'], datetime(1900, 1, 1))])

        self.CHANGE_FILE_RISK_EVENTS[event['path']] = event_time

        # Remove all Events that is not in the threashold period
        self.CHANGE_FILE_RISK_EVENTS = dict(
            filter(lambda elem: self.calc_dif_time(elem[1], event_time) < self.CHANGE_FILE_THRESHOLD_PERIOD,
                   self.CHANGE_FILE_RISK_EVENTS.items()))

        if len(self.CHANGE_FILE_RISK_EVENTS) > self.CHANGE_FILE_THRESHOLD_EVENTS:
            print("POSSIBLE RANSOMWARE: " + str(datetime.now()))
            self.log_ransomware("CHANGE_EVENT")
            return True

        return False

    def validate_delete_event(self, event):
        # Remove all Events that is not in the threashold period
        self.NEW_FILE_RISK_EVENTS = dict(
            filter(lambda elem: self.calc_dif_time(elem[1], event['time']) < self.NEW_FILE_THRESHOLD_PERIOD,
                   self.NEW_FILE_RISK_EVENTS.items()))

        if len(self.NEW_FILE_RISK_EVENTS) < self.NEW_FILE_THRESHOLD_EVENTS:
            return False

        event_time = max(
            [event['time'], self.DELETE_FILE_RISK_EVENTS.get(event['path'], datetime(1900, 1, 1))])

        self.DELETE_FILE_RISK_EVENTS[event['path']] = event_time

        # Remove all Events that is not in the threashold period
        self.DELETE_FILE_RISK_EVENTS = dict(
            filter(lambda elem: self.calc_dif_time(elem[1], event_time) < self.DELETE_FILE_THRESHOLD_PERIOD,
                   self.DELETE_FILE_RISK_EVENTS.items()))

        if len(self.DELETE_FILE_RISK_EVENTS) > self.DELETE_FILE_THRESHOLD_EVENTS:
            print("POSSIBLE RANSOMWARE: " + str(datetime.now()))
            self.log_ransomware("DELETE_EVENT")
            return True
        return False

    def validate_event(self, event):
        # print(event)
        #self.log_ransomware("BEFORE DETECTION")
        if event['message_type'] == "WRITE":
            return self.validate_write_event(event)
        elif event['message_type'] == "REMOVE FILE":
            return self.validate_delete_event(event)
        return False

    def log_ransomware(self, event_name):

        if self.LOG_EVENT_PATH is None:
            return

        with open(self.LOG_EVENT_PATH, "a+") as file:
            file.write("\nDELETE LIST \n")
            file.write(str(self.DELETE_FILE_RISK_EVENTS))
            file.write("\nNEW LIST\n")
            file.write(str(self.NEW_FILE_RISK_EVENTS))
            file.write("\nCHANGE LIST \n")
            file.write(str(self.CHANGE_FILE_RISK_EVENTS))
            file.write("\nRansomware Detected by: {}".format(event_name))
            file.write("\n")
            file.write(
                "-----------------------------------------------------------------------------------------------------"
                "-----------------------------------------------------------------------------------------------------")
