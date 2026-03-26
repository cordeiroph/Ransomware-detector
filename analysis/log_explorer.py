import pandas as pd

pd.set_option('display.max_columns', None)
cols = ["FilePath", "FileType", "Encrypted", "FileSize", "BytesRead", "ModelName", "ModelRunTime", "PMax", "Entropy"]
models = ["Most Common Value", "Collision", "Markov", "Compression", "t-Tuple", "LRS", "MultiMCW Prediction",
          "Lag Prediction", "MultiMMC Prediction", "LZ78Y Prediction"]


file_path = "../data/logs/darrens_dont_append_copy_only/training_1_log_10kb.csv"

df = pd.read_csv(file_path)
mask = df.applymap(type) != bool
d = {True: "True", False: "False"}
df = df.where(mask, df.replace(d))

# df = df[df["ModelName"] == "Most Common Value"]
df = df[df["ModelName"] == "LZ78Y Prediction"]

file_types = df["FileType"].unique()

for file_type in file_types:
    filtered_df = df[df["FileType"] == file_type]

    df_not_encrypted = filtered_df[filtered_df["Encrypted"] == "False"]
    mean_not_encrypted = df_not_encrypted["Entropy"].mean()
    std_not_encrypted = df_not_encrypted["Entropy"].std()
    y = df_not_encrypted[
        (df_not_encrypted["Entropy"] >= (mean_not_encrypted - 2 * std_not_encrypted)) &
        (df_not_encrypted["Entropy"] <= (mean_not_encrypted + 2 * std_not_encrypted))]

    df_encrypted = filtered_df[filtered_df["Encrypted"] == "True"]
    mean_encrypted = df_encrypted["Entropy"].mean()
    std_encrypted = df_encrypted["Entropy"].std()
    x = df_encrypted[(df_encrypted["Entropy"] >= (mean_encrypted - 2 * std_encrypted)) &
                     (df_encrypted["Entropy"] <= (mean_encrypted + 2 * std_encrypted))]

    print("File type: " + file_type)
    print("Not Encrypted")
    print("Mean: " + str(mean_not_encrypted))
    print("std: " + str(std_not_encrypted))
    print("Max Value: " + str(y["Entropy"].max()))
    print("Encrypted")
    print("Mean: " + str(mean_encrypted))
    print("std: " + str(std_encrypted))
    print("Min Value: " + str(x["Entropy"].min()))
    print("\n")
