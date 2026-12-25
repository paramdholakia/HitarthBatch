"""
There are 3 Methods to open a CSV File in python

File Handling : 
    import csv 
    open(), close()

    with open('file_name.csv', 'mode') as variable:
        # code


NumPy  : 
    ndarray

Pandas : 
    Series
    DataFrame
"""



# File Handling : 
# file = open('file_path/file_name.csv', 'mode')

# file = open(file="D:\\Royal Technosoft\\Batches\\Virshwar_Batch\\Core Python\\numpy\\data.csv", mode="r")

# print(file)
# file.read() : It gives us the content inside the file in String data type
# print(file.read())

# file.close()


# File handling Syntax:
# with open('file_path/file_name.csv', 'mode') as f:
    # Code block

# with open(file="D:\\Royal Technosoft\\Batches\\Virshwar_Batch\\Core Python\\numpy\\data.csv", mode="r") as f:
    # print(f.read())
    # print(f.readline())
    # print(f.readline())
    # print(f.readlines())
    # pass
 
# with open(file="D:\\Royal Technosoft\\Batches\\Virshwar_Batch\\Core Python\\numpy\\data.csv", mode="w") as file:
#     file.write("106,Antacid,190,500,7")

# with open(file="D:\\Royal Technosoft\\Batches\\Virshwar_Batch\\Core Python\\numpy\\data.csv", mode="r") as f:
#     print(f.read())


# with open(file="D:\\Royal Technosoft\\Batches\\Virshwar_Batch\\Core Python\\numpy\\data.csv", mode="a") as file:
#     file.write("\n106,Antacid,190,500,7")

"""
Mode	Full form	        Purpose	                                    If file doesn't exist
r	    Read	            Read existing data	                        Error
a	    Append	            Add data at the end	                        Creates file
w	    Write	            Write new data, replacing existing data	    Creates file
x	    Exclusive creation	Create a new file	                        Creates file
r+	    Read and write	    Read and modify	                            Error
a+	    Append and read	    Append and read	                            Creates file
w+	    Write and read	    Overwrite, write and read	                Creates file
"""

# with open("D:\\Royal Technosoft\\Batches\\Virshwar_Batch\\Core Python\\numpy\\data.csv", 'r') as f:
#     print(f.read())



"""
To prevent minor mistakes while reading CSV Files we can use CSV Module

to use CSV model simply write `import csv`
we do not need to install the module as it's pre-installed 
"""

# import csv 
# Reading the CSV Files
# with open(
#     file="D:\\Royal Technosoft\\Batches\\Virshwar_Batch\\Core Python\\numpy\\data.csv", 
#     mode = 'r',
#     newline='') as f:

#     reader = csv.reader(f)

#     header = next(reader)

#     for row in reader:
#         print(row)

# Writing and Creating CSV Files
# data = [
#     ["Patient_ID", "Age", "Drug"],
#     ["P101", 25, "Paracetamol"],
#     ["P102", 42, "Ibuprofen"]
# ]

# with open(file="patient.csv", mode="w", newline="") as f:
#     writer = csv.writer(f)
#     writer.writerows(data)
#     writer.writerow(['P103', 45, "Amoxicillin"])

# w = csv.writer(f) # gives us the writer for writing in csv files

# w.writerow([list]) # writes one single row in the CSV file

# w.writerows([[list1],[list2],[list3]]) # Writes multiple rows in the CSV file





# Reading CSV Files as Dictionary
import csv
with open("data.csv", "r", newline='') as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)


medicine = {
        "Drug_ID" : 107, 
        "Drug_Name" : "Zovirax",
        "Strength_mg" : 200,
        "Stock" : 20,
        "Price" : 200    
    }

with open("data.csv", "a", newline="") as f:
    writer = csv.DictWriter(f, medicine.keys())
    writer.writerow(medicine)

