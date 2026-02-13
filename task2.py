marks = [45, 78, 90, 33, 60]
pass_counter = 0
fail_counter = 0

for i in marks:
    if i >= 50:
        print("pass")
        pass_counter = pass_counter+1
    else:
        print("fail")
        fail_counter = fail_counter+1
print("Total Students Passed:", pass_counter)
print("Total Students Failed:", fail_counter)