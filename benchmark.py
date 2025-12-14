import csv
import timeit
from custom_csv import CustomCsvReader, CustomCsvWriter

TEST_FILE = "test_data.csv"

def custom_read():
    reader = CustomCsvReader(TEST_FILE)
    for _ in reader:
        pass

def std_read():
    with open(TEST_FILE, "r", encoding="utf-8") as f:
        for _ in csv.reader(f):
            pass

def custom_write():
    reader = CustomCsvReader(TEST_FILE)
    data = list(reader)
    writer = CustomCsvWriter("custom_out.csv")
    writer.writerows(data)
    writer.close()

def std_write():
    with open(TEST_FILE, "r", encoding="utf-8") as f:
        data = list(csv.reader(f))
    with open("std_out.csv", "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(data)

print("Custom Read:", timeit.timeit(custom_read, number=3))
print("Std Read:", timeit.timeit(std_read, number=3))
print("Custom Write:", timeit.timeit(custom_write, number=3))
print("Std Write:", timeit.timeit(std_write, number=3))
