""" 
Flow Control statements


break : break statement is used to immedieatly stop the loop execution, it is generally written with a condition 
        it does not terminate entire Python Program but it terminates the nearest enclosing loop when executed

continue : continue statement is used to SKIP the current loop Iteration
"""

# medicines = ["Ibuprofen", "Amoxicylin", "Paracetamol", "Azithromycin", "Cetrizine"]

# for i in medicines:
#     print(f"Searching : {i}")
#     if i == "Amoxicylin":
#         print("MEDICINE FOUND!")
#         break
# print("Search Completed")

# temperatureReadings = [2.5, 3.1, 4.2, 15.3, 2.7, 15.9, 6.2]

# for temperature in temperatureReadings:
#     print(f"Temperature on Test : {temperature}")
#     if temperature > 10:
#         print("CRITICAL TEMPERATURE REACHED!")
#         print("ABORTING PROCESS")
#         break

# print("Processing Finished")


# -------------------------------------------------

# range(start, stop, step) # Stop value is exclusive
# range(1, 11) : range(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
#                                                  i

# for i in range(1, 11):
#     if i % 2 != 0: 
#         continue

#     print(i ** 2)

# lab_values = [1.2, 1.5, -1, 1.8, 0, 2.1, -3]
#                                      val

# for value in lab_values:
#     if value < 0:
#         continue
#     print(value)




# ----------------------------------------------------------------------------------------

# pass Statement
# pass Statement does nothing, it is a placeholder for code block
# it is used for future feature implementation, where we don't know the code yet
# it allows us to write other code without Python generating Code indentation errors

i = 18
if i % 2 == 0:
    # THIS FEATURE IS PENDING
    pass 