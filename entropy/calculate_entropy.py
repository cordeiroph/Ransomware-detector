import csv
import os
import time
import pandas as pd
import pathlib
from datetime import datetime
from entropy.models.SP90Bv2_predictors import Lag, MultiMMC, LZ78Y
from entropy.models.markov import markov_test
from entropy.models.maurer import maurer_universal_statistic
from entropy.models.mostCommonValue import most_common
from entropy.models.noniid_collision import collision_test
from utils.util90b import to_dataset, mapData


def entropy_test(path, log_path, entropy_func, entropy_param=None):
    if entropy_param is None:
        entropy_param = {}
    for root, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)
            t1 = datetime.now()
            entropy_value = entropy_func(file_path, entropy_param)
            t2 = datetime.now()
            entropy_time = t2 - t1
            file_size = os.path.getsize(file_path)
            with open(log_path, "a", newline='') as current_file:
                obj = csv.writer(current_file)
                obj.writerow((file_path, entropy_value, entropy_time, file_size))


def entropy_test_df(path, csv_path, entropy_func, entropy_param=None):
    if entropy_param is None:
        entropy_param = {}
    if os.path.isfile(csv_path):
        df = pd.read_csv(csv_path)
    else:
        df = pd.DataFrame(columns=["FilePath", "FileType", "Encrypted", "FileSize", "BytesRead", "ModelName",
                                   "ModelRunTime", "PMax", "Entropy"])

    for root, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)
            df = entropy_func(file_path, entropy_param, df)

    df.to_csv(csv_path, index=False)

def calc_dif_time(time):
    current_time = datetime.now()
    dif_time = current_time - time
    return dif_time.total_seconds()

def entropy_live(datafile, params, entropy_cache = None, event_time = None):
    bits_per_symbol = params["bits_per_symbol"]
    max_bytes = params["max_bytes"]

    if entropy_cache is not None:
        entropy_cache = dict(
            filter(lambda elem: calc_dif_time(event_time) < params["cache_threshold_period"], 
                entropy_cache.items()))
        
        cache_value = entropy_cache.get(datafile, None)
        if cache_value is not None:
            # print("Return Cache")
            return cache_value, entropy_cache


    with open(datafile, 'rb') as file:
        file_type = pathlib.Path(datafile).suffix
        # Read in raw bytes and convert to list of output symbols
        bytes_in = bytearray(file.read(max_bytes))
        dataset = to_dataset(bytes_in, bits_per_symbol)

        if file_type.lower() in ['.csv', '.docx', '.pptx', '.xlsx']:
            p_max, entropy = most_common(dataset)
        elif file_type.lower() in [".gif"]:
            entropy = 0
        else:
            p_max, entropy = LZ78Y(dataset)

        if entropy_cache is not None:
            entropy_cache[datafile] = entropy
            #print("Save Cache")
            return entropy, entropy_cache

        return entropy


def all_entropy(datafile, params, df):
    bits_per_symbol = params["bits_per_symbol"]
    use_bits = params["use_bits"]
    max_bytes = params["max_bytes"]
    encrypted = str(params["encrypted"])
    verbose = params["verbose"]
    save = params["save"]
    file_size = os.path.getsize(datafile)

    with open(datafile, 'rb') as file:
        file_type = pathlib.Path(datafile).suffix
        # Read in raw bytes and convert to list of output symbols
        bytes_in = bytearray(file.read(max_bytes))
        dataset = to_dataset(bytes_in, bits_per_symbol)

        k = len(set(dataset))

        if verbose:
            # print file and dataset details
            print("Read in file %s, %d bytes long." % (datafile, len(bytes_in)))
            print("Dataset: %d %d-bit symbols, %d symbols in alphabet." % (len(dataset), bits_per_symbol, k))
            print("Output symbol values: min = %d, max = %d" % (min(dataset, default=0), max(dataset, default=0)))

        #
        if use_bits < bits_per_symbol:
            mask = (2 ** use_bits) - 1
            dataset = [s & mask for s in dataset]
            k = len(set(dataset))
            if verbose:
                print("* Using only low %d bits out of %d. %d symbols in reduced alphabet." % (
                    use_bits, bits_per_symbol, k))
                print("* Using output symbol values: min = %d, max = %d" % (min(dataset), max(dataset)))

        # some estimates require mapping the dataset to sequential outputs starting at 0
        mapped = mapData(dataset)

        if verbose:
            print("\nRunning entropic statistic estimates:")

        # Section 6.3.1 The Most Common Value Estimate
        start_time = time.time()
        p_max, entropy = most_common(dataset)
        end_time = time.time()
        if verbose:
            print("- Most Common Value Estimate: p(max) = %g, min-entropy = %g" % (p_max, entropy))
        if save:
            df = df.append({"FilePath": datafile, "FileType": file_type, "Encrypted": encrypted,
                            "FileSize": file_size, "BytesRead": len(bytes_in), "ModelName": "Most Common Value",
                            "ModelRunTime": end_time - start_time, "PMax": p_max, "Entropy": entropy},
                           ignore_index=True)

        # Section 6.3.2 The Collision Estimate
        start_time = time.time()
        p_max, entropy = collision_test(dataset, k)
        end_time = time.time()
        if verbose:
            print("- Collision Estimate: p(max) = %g, min-entropy = %g" % (p_max, entropy))
        if save:
            df = df.append({"FilePath": datafile, "FileType": file_type, "Encrypted": encrypted,
                            "FileSize": file_size, "BytesRead": len(bytes_in), "ModelName": "Collision",
                            "ModelRunTime": end_time - start_time, "PMax": p_max, "Entropy": entropy},
                           ignore_index=True)

        # Section 6.3.3 The Markov Estimate
        # If more than 6 bits per symbol, map down to 6 bits per symbol and run Markov test
        start_time = time.time()
        if use_bits > 6:
            p_max, entropy = markov_test([s & 63 for s in dataset], 64, 0.99)
            if verbose:
                print("- Markov Estimate (map 6 bits): p(max) = %g, min-entropy = %g" % (p_max, entropy))
        else:
            p_max, entropy = markov_test(mapped, k, 0.99)
            if verbose:
                print("- Markov Estimate: p(max) = %g, min-entropy = %g" % (p_max, entropy))
        end_time = time.time()
        if save:
            df = df.append({"FilePath": datafile, "FileType": file_type, "Encrypted": encrypted,
                            "FileSize": file_size, "BytesRead": len(bytes_in), "ModelName": "Markov",
                            "ModelRunTime": end_time - start_time, "PMax": p_max, "Entropy": entropy},
                           ignore_index=True)

        # Section 6.3.4 The Compression Estimate
        start_time = time.time()
        p_max, entropy = maurer_universal_statistic(mapped, k)
        end_time = time.time()
        if verbose:
            print("- Compression Estimate: p(max) = %g, min-entropy = %g" % (p_max, entropy))
        if save:
            df = df.append({"FilePath": datafile, "FileType": file_type, "Encrypted": encrypted,
                            "FileSize": file_size, "BytesRead": len(bytes_in), "ModelName": "Compression",
                            "ModelRunTime": end_time - start_time, "PMax": p_max, "Entropy": entropy},
                           ignore_index=True)

        # # Section 6.3.5 The t-Tuple Estimate
        # start_time = time.time()
        # p_max, entropy = t_tuple(dataset)
        # end_time = time.time()
        # if verbose:
        #     print("- t-Tuple Estimate: p(max) = %g, min-entropy = %g" % (p_max, entropy))
        # if save:
        #     df = df.append({"FilePath": datafile, "FileType": file_type, "Encrypted": encrypted,
        #                     "FileSize": file_size, "BytesRead": len(bytes_in), "ModelName": "t-Tuple",
        #                     "ModelRunTime": end_time - start_time, "PMax": p_max, "Entropy": entropy},
        #                    ignore_index=True)
        #
        # # Section 6.3.6 The LRS Estimate
        # start_time = time.time()
        # p_max, entropy = LRS_estimate(dataset)
        # end_time = time.time()
        # if verbose:
        #     print("- LRS Estimate: p(max) = %g, min-entropy = %g" % (p_max, entropy))
        # if save:
        #     df = df.append({"FilePath": datafile, "FileType": file_type, "Encrypted": encrypted,
        #                     "FileSize": file_size, "BytesRead": len(bytes_in), "ModelName": "LRS",
        #                     "ModelRunTime": end_time - start_time, "PMax": p_max, "Entropy": entropy},
        #                    ignore_index=True)

        if verbose:
            print("\nRunning predictor estimates:")

        # # Section 6.3.7 Multi Most Common in Window prediction estimate
        # start_time = time.time()
        # p_max, entropy = MultiMCW(dataset, verbose)
        # end_time = time.time()
        # if verbose:
        #     print("MultiMCW Prediction Estimate: p(max) = %g, min-entropy = %g\n" % (p_max, entropy))
        # if save:
        #     df = df.append({"FilePath": datafile, "FileType": file_type, "Encrypted": encrypted,
        #                     "FileSize": file_size, "BytesRead": len(bytes_in), "ModelName": "MultiMCW Prediction",
        #                     "ModelRunTime": end_time - start_time, "PMax": p_max, "Entropy": entropy},
        #                    ignore_index=True)

        # Section 6.3.8 Lag prediction estimate
        start_time = time.time()
        p_max, entropy = Lag(dataset, verbose)
        end_time = time.time()
        if verbose:
            print("Lag Prediction Estimate: p(max) = %g, min-entropy = %g\n" % (p_max, entropy))
        if save:
            df = df.append({"FilePath": datafile, "FileType": file_type, "Encrypted": encrypted,
                            "FileSize": file_size, "BytesRead": len(bytes_in), "ModelName": "Lag Prediction",
                            "ModelRunTime": end_time - start_time, "PMax": p_max, "Entropy": entropy},
                           ignore_index=True)

        # Section 6.3.9 MultiMMC prediction estimate
        start_time = time.time()
        p_max, entropy = MultiMMC(dataset, verbose)
        end_time = time.time()
        if verbose:
            print("MultiMMC Prediction Estimate: p(max) = %g, min-entropy = %g\n" % (p_max, entropy))
        if save:
            df = df.append({"FilePath": datafile, "FileType": file_type, "Encrypted": encrypted,
                            "FileSize": file_size, "BytesRead": len(bytes_in), "ModelName": "MultiMMC Prediction",
                            "ModelRunTime": end_time - start_time, "PMax": p_max, "Entropy": entropy},
                           ignore_index=True)

        # Section 6.3.10 LZ78Y prediction estimate
        start_time = time.time()
        p_max, entropy = LZ78Y(dataset, verbose)
        end_time = time.time()
        if verbose:
            print("LZ78Y Prediction Estimate: p(max) = %g, min-entropy = %g" % (p_max, entropy))
        if save:
            df = df.append({"FilePath": datafile, "FileType": file_type, "Encrypted": encrypted,
                            "FileSize": file_size, "BytesRead": len(bytes_in), "ModelName": "LZ78Y Prediction",
                            "ModelRunTime": end_time - start_time, "PMax": p_max, "Entropy": entropy},
                           ignore_index=True)

        if verbose:
            print("-----------------------")
            print("\n")

        return df
