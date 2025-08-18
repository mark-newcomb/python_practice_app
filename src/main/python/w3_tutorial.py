# W3 Schools Tutorial
from random import randint

def main():
    """
    Main function of the W3 Schools tutorial script
    """
    print(f"Welcome to W3Tutorial!")
    # Continue at Python Tuples

def print_collections():
    my_list = [75,80,95,85,70]
    reversed_list = my_list.reverse()
    print(f"List: {sorted(my_list)}; Length: {len(my_list)}; Reverse: {reversed_list}")
    # Access item
    print(f"{my_list[2]} should equal 95")
    # Change specific item
    my_list[2] = 92
    print(f"My list: {my_list[2]} should now equal 92")
    # Insert at specific spot
    my_list.insert(2, 88)
    print(my_list)
    # Remove specific item
    my_list.remove(70)
    print(my_list)
    doubled_list = [item for item in my_list for x in range(2)]
    for item in doubled_list:
        print(f"{item}")


def explore_booleans():
    print(f"{type(True)}")
    my_bool = True
    print(isinstance(my_bool, str))
    my_num = 7
    other_num = 7
    if my_num is other_num:
        print(f"My number {my_num} is also exactly like the other_num.")


def modify_strings():
    my_name = "Mark Newcomb"
    my_string = f"My name is {my_name} and I'm 38 years old.    ".rstrip().lower()
    print(my_string)

def convert_types():
    my_int = int(input("Enter a number: "))
    my_float = float(input("Enter a number: "))
    rand_int = randint(1, 100)
    print(f"Your number is {my_int}.")
    print(f"Random number is {rand_int}.")

def print_data_types():
    str_type = "String type"
    int_type = 10
    float_type = 25.5
    tuple_type = (1, 2, 3)
    dict_type = {'a': 1, 'b': 2, 'c': 3}
    range_type = range(5)
    none_type = None
    bool_type = False
    set_type = {"Mark","Marissa","Hazel","Hudson"}
    list_type = [str_type, int_type, float_type, tuple_type, dict_type, range_type, none_type, set_type]
    for item in list_type:
        print(f"{item} is of type: {type(item)}")
    print(f"{list_type} is of type: {type(list_type)} and {bool_type} is of type: {type(bool_type)}")

def unpack_list():
    list_to_unpack = ['Mark','Marissa','Hazel','Hudson']
    dad, mom, daughter, son = list_to_unpack
    print(f"The items we got unpacked are: {dad}, {mom}, {daughter}, {son}")

if __name__ == "__main__":
    main()
