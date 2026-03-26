from ransomware.models.ransomware_detector import RansomwareDetector
from utils.data_clean_util import clean_output_windows
from utils.main import main
from pathlib import Path
import entropy.calculate_entropy as entropy
import argparse
import os


RANSOMWARE_FOLDER_PATH = "data/testing"

main(ransomware={"run": True, "decrypt": False, "encrypt_type": 2, "start_delay_sec": 1, "dir": RANSOMWARE_FOLDER_PATH})