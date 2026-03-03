import pymongo

my_client=pymongo.MongoClient("mongodb://localhost:27017/")

my_db=my_client['mydb']
my_col=my_db['Employee']

def insert_data():
    query={}
    while True:
        key=input("Enter Key : ")
        value=input("Enter Value : ")
        query[key]=value
        validation=input("Do You want add more y/n : ")
        if 'n' in validation:
            break
    print(query)
    my_col.insert_one(query)
    return f'This Data Was Successfully inserted'

def get_all_data():
    emp=[]
    for data in my_col.find():
        emp.append(data)
    return emp

def get_single_data():
    key=input("Enter key for get Data : ")
    value=input("Enter Value for get data : ")
    if my_col.find_one({key:value}):
        return my_col.find_one({key:value})
    else:
        return f"Data with This '{key} : {value}' key value pair not found"

def update_data():
    old_key=input("Enter Old Key : ")
    old_value=input("Enter Old Value : ")
    query={old_key:old_value}
    if my_col.find_one(query):
        new_value=input(f"Enter New Value For '{old_key}' This Key :  ")
        new_query={"$set":{old_key:new_value}}
        my_col.update_one(query,new_query)
        return f"Data Successfully Updated"
    else : 
        return f"{query} This Pair was not found "

def delete_data():
    user_key=input("Enter Key : ")
    user_value=input("Enter Value : ")
    if my_col.find_one({user_key:user_value}):
        my_col.delete_one({user_key:user_value})
        return "Your Data Was Suceesfully Deleted"
    else:
        return f'Inavlid Key and Value'

def MongoDB(inp):
    if 'a' in inp:
        print(get_all_data())
    elif 'g' in inp:
        print(get_single_data())
    elif 'n' in inp:
        print(insert_data())
    elif 'u' in inp:
        print(update_data())
    elif 'd' in inp:
        print(update_data())

while True:
    print("Get All Data type a")
    print("Get Single Data type g")
    print("Add New Data type n")
    print("Update Data type u")
    print("Delete Data type d")
    inp=input("Enter Here : ")
    commands=['a','g','n','u','d']
    if  inp in commands :
        MongoDB(inp)
        last_inp=input("Do You Want To Exit y/n : ")
        if 'y' in last_inp:
            print("Exit !")
            break
    elif not inp in commands:
        print("Invalid Command")
