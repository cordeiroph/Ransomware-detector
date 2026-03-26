from datetime import datetime, timedelta


def is_path(value):
    if (value.startswith("/")):
        return True
    return False


def is_message_type(value):
    if "wrdata" in value.lower():
        return True
    elif "rddata" in value.lower():
        return True
    elif "unlink" in value.lower():
        return True
    return False


def get_message_type(value):
    if value is None:
        return None
    elif "wrdata" in value.lower():
        return "WRITE"
    elif "rddata" in value.lower():
        return "READ"
    elif "unlink" in value.lower():
        return "REMOVE FILE"
    else:
        return None


def get_message_type_windows(value):
    if value == 1:
        return "WRITE"
    elif value == 2:
        return "REMOVE FILE"
    elif value == 3:
        return "WRITE"
    else:
        return "NONE"


def get_bytes(value):
    if value is None:
        return None
    if "B=" in value:
        return int(value[2:], 16)
    else:
        return None


def is_bytes(value):
    if "B=" in value:
        return True


def convert_time(value):
    t = datetime.strptime(value, "%H:%M:%S.%f")
    delta = timedelta(hours=t.hour, minutes=t.minute, seconds=t.second, microseconds=t.microsecond)
    return int(round(delta.total_seconds() * 1e3))


def clean_output(value):
    # value = value.decode("utf-8")
    values = value.split(" ")
    bt = get_bytes(next(filter(lambda x: is_bytes(x), values), "B=0"))
    paths = list(filter(lambda x: is_path(x), values))
    path = next(reversed(paths), None)
    if path is not None:
        path_pt = path.split("/")
        if len(path_pt) > 0:
            path_pt.pop()
        path = "/".join(path_pt)
    message_type = get_message_type(next(filter(lambda x: is_message_type(x), values), None))
    message_block = {"message_type": message_type, "time": convert_time(values[0]), "path": path,
                     "bytes": bt}
    return message_block


def convert_filetime(filetime):
    EPOCH_AS_FILETIME = 116444736000000000
    HUNDREDS_OF_NANOSECONDS = 10000000
    dt = datetime.fromtimestamp((filetime - EPOCH_AS_FILETIME) / HUNDREDS_OF_NANOSECONDS)
    return dt


def clean_output_windows(value):
    message_block = {"message_type": get_message_type_windows(value[0]), "time": value[2], "path": value[1],
                     "bytes": value[3], "creationTime": convert_filetime(value[4]), 'entropy': value[5]}
    return message_block
