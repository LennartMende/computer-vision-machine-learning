def modify_list(lst):
    lst.append(4)
    lst = [7, 8, 9]
    return lst
 
my_list = [1, 2, 3]
new_list = modify_list(my_list)
print(my_list)
print(new_list)