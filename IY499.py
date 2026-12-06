'''
import modules, configure the csv file path and identify the structure and score columns
of the csv files
'''
import csv
import math
import shutil
from pathlib import Path
from tempfile import NamedTemporaryFile
# Keep the imported copy beside this script under the name scores.csv.
ACTIVE_FILE = Path(__file__).with_name("scores.csv")
#file reading and  identification
def load_score(path):

    with open(path,newline="",encoding="utf-8-sig")as file:
        rows = csv.reader(file, strict=True)
# Read the first row, defaulting to []. Strip whitespace from both ends of each
 # field
        first = next(rows, [])
        headings= [value.strip() for value in first]
        keys = [value .casefold().replace("","").replace("_","") for value in headings]
# Assume a header if Name is present and there are fewer than three fields or a
# non-number from the third field onward.
        has_header = "name" in keys and (len(first) < 3 or not all(is_number(v) for v in first[2:]))
        if has_header:
            if len(set(keys)) != len(keys) or " " in keys:
                raise ValueError("colum headings must be unique and non-empty")
# Without a header, expect name and section first, then label the scores
# Assignment1, Assignment2 and so on.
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
            rows = csv .reader(file ,strict = True)
#Validate records and calculate each student's average
        if not subjects:
            raise ValueError("include at least one score column")
        students=[]
        for row in rows:
            if not row:
                continue
            if len(row) != len(first) or not row [name_index]. strip():
                raise ValueError(f"check the name and column count online{rows.line_num}")
            if not all (is_number(row[i]) for i in indices):
                raise ValueError(f"expected numeric scores on line {rows.line_num}")
# Convert scores to floats. Store one dictionary per student and round the
# average to three decimal places.
            scores=[float(row[i]) for i in indices]
            students.append(dict(
                name=row[name_index],
                section=row[section_index] if section_index is not None else "",
                scores=scores,
                average=round(sum(scores)/len(scores), 3)
))
    if not students:
        raise ValueError("the file contains no student records.")
    return subjects,students
def is_number(value):
    try:
        return math.isfinite(float(value))
    except ValueError:
        return False
def read_csv(fname):
    try:
        return load_score(fname)[1]
    except (OSError,ValueError,csv.Error) as error:
        print(error)
        return None
#Import a new CSV and replace the active copy
def import_csv(source, destination):
    with NamedTemporaryFile(dir=destination.parent, delete=False)as temp:
        staged =Path(temp.name)
        try:
            shutil.copyfile(source,staged)
            result=load_score(staged)
            staged.replace(destination)
            return result
        finally:
            staged.unlink(missing_ok=True)

def write_csv(fname,student_data):
        try:
         with open(fname,student_data):
            with open(fname,'w',newline='')as file:
                csv_writer=csv.writer(file)
                for student in student_data:
                    name=student['name']
                    section=student['section']
                    scores = student['scores']
                    row = [name, section]+list(map(str,scores))
                    csv_writer.writerow(row)
        except(PermissionError,IsADirectoryError):
            print(f"error occurred when opening{fname} to write")
        except Exception as error:
        
            print(f"An unexpected error occurred:{e}")

def filter_section(student_data, section_name):
    return[student for student in student_data if student['section']==section_name]
def filter_average (student_data, min_inc, max_exc):
    return[
        student for student in student_data
        if min_inc <=student['average']< max_exc
    ]

def split_section(fname):
    student_data= read_csv(fname)
    if student_data is None :
        return
    sections= {student['section']for student in student_data}
    if '.'in fname :
        base_name =fname.rsplit('.',1)[0]
    else:
        base_name = fname
    for section_name in sections:
        section_data =filter_section(student_data, section_name)
        output_file= f"{base_name}_section_{section_name}.csv"
        write_csv(output_file,section_data)
def get_stats(nums):
# Find the mean, minimum, maximum and range of a non-empty list.
    mean= sum(nums)/ len(nums)
    minimum= min(nums)
    maximum= max (nums)
    rng = maximum - minimum
    std_dev =  (sum ([(n-mean)** 2 for n in nums])/ len(nums)) ** 0.5
    return{

         "mean":mean,
         "std_dev":std_dev,
         "min":minimum,
         "max":maximum,
          "range":rng
}
# The first summary covers student averages. The rest cover individual subjects in column
# order.
def get_assignment_stats(student_data):
    averages = [student['average'] for student in student_data]

    return_list = [get_stats(averages)]

    num_assignments = len(student_data[0]['scores'])

    for i in range(num_assignments):

        scores = [student['scores'][i] for student in student_data]

        return_list.append(get_stats(scores))

    return return_list

# I edited it in Visual Tkinter and exported the Tkinter code below.
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

root = tk.Tk()
root.title("Student Score Analysis System")
root.geometry("960x640")
root.configure(bg="#f3f5f8")
root.resizable(False, False)

heading = tk.Label(root, text="Student Score Analysis System", font=("Arial", 24, "bold"), bg="#f3f5f8", fg="#172b4d", anchor="w")
heading.place(x=24, y=16, width=912, height=44)
import_button = ttk.Button(root, text="Import CSV")
import_button.place(x=24, y=76, width=140, height=34)
file_label = tk.Label(root, text="No CSV loaded", anchor="w", bg="#f3f5f8")
file_label.place(x=180, y=76, width=750, height=34)
section_label = tk.Label(root, text="Section", anchor="w", bg="#f3f5f8")
section_label.place(x=24, y=130, width=200, height=24)
section_selector = ttk.Combobox(root, values=("All sections",), state="readonly")
section_selector.place(x=24, y=160, width=200, height=34)
min_label = tk.Label(root, text="Minimum average (inclusive)", anchor="w", bg="#f3f5f8")
min_label.place(x=240, y=130, width=220, height=24)
min_entry = ttk.Entry(root)
min_entry.place(x=240, y=160, width=220, height=34)
max_label = tk.Label(root, text="Maximum average (exclusive)", anchor="w", bg="#f3f5f8")
max_label.place(x=476, y=130, width=220, height=24)
max_entry = ttk.Entry(root)
max_entry.place(x=476, y=160, width=220, height=34)
filter_button = ttk.Button(root, text="Apply Filter")
filter_button.place(x=712, y=160, width=136, height=34)
reset_button = ttk.Button(root, text="Reset")
reset_button.place(x=856, y=160, width=80, height=34)
records_button = ttk.Button(root, text="Student Records")
records_button.place(x=24, y=218, width=160, height=34)
stats_button = ttk.Button(root, text="Statistics")
stats_button.place(x=194, y=218, width=150, height=34)
result_table = ttk.Treeview(root, columns=("name", "section", "score", "average"), show="headings")
result_table.place(x=24, y=266, width=892, height=278)
result_table.heading("name", text="Name")
result_table.heading("section", text="Section")
result_table.heading("score", text="Assignment 1")
result_table.heading("average", text="Average")
vertical_scroll = ttk.Scrollbar(root, orient="vertical", command=result_table.yview)
vertical_scroll.place(x=918, y=266, width=18, height=278)
horizontal_scroll = ttk.Scrollbar(root, orient="horizontal", command=result_table.xview)
horizontal_scroll.place(x=24, y=546, width=892, height=17)
result_table.configure(yscrollcommand=vertical_scroll.set, xscrollcommand=horizontal_scroll.set)
export_button = ttk.Button(root, text="Export CSV")
export_button.place(x=24, y=582, width=140, height=34)
split_button = ttk.Button(root, text="Split by Section")
split_button.place(x=174, y=582, width=164, height=34)
status_label = tk.Label(root, text="0 records displayed", anchor="e", bg="#f3f5f8", fg="#41566e")
status_label.place(x=350, y=582, width=586, height=34)


subjects = []
students = []
def choose_csv():
    global subjects, students
    path = filedialog.askopenfilename(
        filetypes=[("CSV files", "*.csv")]
    )

    if not path:
        return

    try:
        subjects, students = import_csv(path, ACTIVE_FILE)
        sections = sorted({
            student["section"]
            for student in students
            if student["section"]
        })

        section_selector.configure(
            values=["All sections"] + sections
        )

        section_selector.set("All sections")

        file_label.configure(text=Path(path).name)

        # Clear previous records
        result_table.delete(*result_table.get_children())

        # Place subject columns between Section and Average to match the imported file.
        columns = ["Name", "Section"] + subjects + ["Average"]
        result_table.configure(columns=columns)

        for column in columns:
            result_table.heading(column, text=column)
            result_table.column(column, width=120)

        # Display student records
        for student in students:
            result_table.insert("", "end", values=[
                student["name"],
                student["section"],
                *student["scores"],
                student["average"]
            ])

        # Update record count
        status_label.configure(
            text=f"{len(students)} records displayed"
        )

    except Exception as error:
        messagebox.showerror("Import failed", str(error))


import_button.configure(command=choose_csv)
def apply_filter():
    try:
        selected_section = section_selector.get()

        minimum = float(min_entry.get() or "-inf")
        maximum = float(max_entry.get() or "inf")

        if minimum >= maximum:
            raise ValueError("Invalid average range.")
# Start with all students each time. Filter by section if selected, then by average.
        results = students

        if selected_section not in ("", "All sections"):
            results = filter_section(
                results, selected_section
            )

        results = filter_average(
            results, minimum, maximum
        )

        result_table.delete(
            *result_table.get_children()
        )

        for student in results:
            result_table.insert("", "end", values=[
                student["name"],
                student["section"],
                *student["scores"],
                student["average"]
            ])

        status_label.configure(
            text=f"{len(results)} records displayed"
        )

    except Exception as error:
        messagebox.showerror("Filter failed", str(error))


filter_button.configure(command=apply_filter)
# Select all sections, clear both entries and run the same filter to restore the full list.
def reset_filter():
    section_selector.set("All sections")
    min_entry.delete(0, "end")
    max_entry.delete(0, "end")
    apply_filter()


reset_button.configure(command=reset_filter) 
root.mainloop()

