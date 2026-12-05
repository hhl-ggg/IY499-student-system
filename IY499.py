'''
import modules, configure the csv file path and identify the structure and score columns
of the csv files
'''
import csv
import math
import shutil
from pathlib import Path
from tempfile import NamedTemporaryFile
#file location
ACTIVE_FILE = Path(__file__).with_name("scores.csv")
#file reading and  identification
def load_score(path):

    with open(path,newline="",encoding="utf-8-sig")as file:
        row =csv. reader(file, strict=True)
        first =next(row,[])
        headings= [value.strip() for value in first]
        keys = [value .casefold().replace("","").replace("_","") for value in headings]
        has_header = "name" in keys and (len(first) < 3 or not all(is_number(v) for v in first[2:]))
        if has_header:
            if len(set(keys)) != len(keys) or " " in keys:
                raise ValueError("colum headings must be unique and non-empty")
            name_index = keys .index("name")
            section_index =keys .index ("section")if "section" in keys else None
            indices=[i for i, key in enumerate(keys)
            if key not in {"name", "id","studentid","section"}]
            subjects = [headings[i] for i in indices]
        else:
            name_index, section_index= 0,1
            indices = list(range(2, len(first)))
            subjects=[f"Assignment{i + 1}"for i in range (len(indices))]
            file.seek(0)
            rows = csv .reader(file ,strict = Ture)
