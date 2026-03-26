from utils.data_clean_util import clean_output


class Redfish:
    file_path = ""
    delete_event_list = {}
    read_bytes = {}
    write_bytes = {}
    N = 10
    T = 10000  # milliseconds
    V = 107  # k/b
    previous_message_block = None

    def __init__(self):
        pass

    def run(self, message_block):
        path = message_block["path"]
        if message_block["message_type"] == "READ":
            self.read_bytes[path] = self.read_bytes.get(path, 0) + message_block["bytes"]
        if message_block["message_type"] == "WRITE":
            self.write_bytes[path] = self.write_bytes.get(path, 0) + message_block["bytes"]
        if message_block["message_type"] in ["WRITE", "REMOVE FILE", "TRUNCATE FILE"]:
            time = message_block["time"]

            self.delete_event_list[str(time)] = min(self.read_bytes.get(path, 0), self.write_bytes.get(path, 0))
            self.read_bytes[path] = 0
            self.write_bytes[path] = 0

            if len(self.delete_event_list) != 0:

                while (time - int(min(self.delete_event_list.keys()))) > self.T:
                    self.delete_event_list.pop(min(self.delete_event_list.keys()))

                if len(self.delete_event_list) == self.N:
                    read_write_bytes = 0

                    temp_max = max(self.delete_event_list.keys())  # time
                    temp_min = min(self.delete_event_list.keys())  # time

                    for event in self.delete_event_list:
                        read_write_bytes += int(event)

                    read_write_speed = (read_write_bytes / 1000) / ((int(temp_max) - int(temp_min)) / 1000)

                    if read_write_speed > self.V:
                        print(path)
                        print("RANSOMWARE ATTACK DETECTED")
                        exit()
                elif len(self.delete_event_list) > self.N:
                    self.delete_event_list.pop(min(self.delete_event_list.keys()))

    def validate_event(self, message_block):
        if message_block["message_type"] is None and message_block[
            "path"] is None and self.previous_message_block is not None:
            self.run(self.previous_message_block)
            self.previous_message_block = None
        elif self.previous_message_block is None and message_block["message_type"] is not None and message_block[
            "path"] is not None:
            self.previous_message_block = message_block
        elif message_block["message_type"] is None or message_block[
            "path"] is None or self.previous_message_block is None:
            self.previous_message_block = None
        elif self.previous_message_block["path"] == message_block["path"] and self.previous_message_block[
            "message_type"] == message_block["message_type"]:
            if self.previous_message_block["bytes"] is not None and message_block["bytes"] is not None:
                self.previous_message_block["bytes"] = self.previous_message_block["bytes"] + message_block["bytes"]
        else:
            self.run(self.previous_message_block)
            self.previous_message_block = message_block
