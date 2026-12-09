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


with open(file="D:\\Royal Technosoft\\Batches\\Virshwar_Batch\\Core Python\\numpy\\data.csv", mode="a") as file:
    file.write("\n106,Antacid,190,500,7")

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