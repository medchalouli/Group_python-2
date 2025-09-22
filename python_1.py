import environment as env

list_num = [ 1 , 2 ,3,3, 4 ,2 ,5 ,6, 6 ,7]

def non_duplication(variable):
    return list(set(variable))
print(non_duplication(list_num))
Password = env.get("PASSWORD")