"""
CSV Age Calculator

Reads a CSV file with names and birthdays, calculates each person's current age,
and writes the results to a new CSV file. Invalid date entries are logged in 'errors.log'.

Input CSV columns:
    - name       : person's name
    - birthday   : date of birth (YYYY-MM-DD)

Output CSV columns:
    - name
    - birthday
    - age

Usage:
    python main.py
"""
import csv
from datetime import datetime


with open('input.csv', 'r', encoding='utf-8') as src_file: # opening and reading of a source file
    reader = csv.reader(src_file)
    next(reader) # skipping header

    today = datetime.now()

    with open('output.csv', 'w', encoding='utf-8', newline='') as new_file: # opening and writing of an output file
        with open('errors.log', 'a', encoding='utf-8', newline='') as errors_file:  # opening and appending an error lines from source file

            writer = csv.writer(new_file)
            writer.writerow(('name','birthday','age')) # writing header

            for name, b_day in reader:
                try:
                    b_day_datetime_obj = datetime.fromisoformat(b_day)

                    if (today.month, today.day) >= (b_day_datetime_obj.month, b_day_datetime_obj.day):
                        age = today.year - b_day_datetime_obj.year
                    else:
                        age = today.year - b_day_datetime_obj.year - 1

                    writer.writerow((name,b_day_datetime_obj.date(),age))

                except ValueError: # catching an error of a date format
                    errors_file.write(f'{name},{b_day}\n')