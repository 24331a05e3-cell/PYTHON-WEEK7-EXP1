#24331A05E3
#pass list as an argument to a function
# pass list as an argument to a function
def list_func(lst):
    print("Elements present: ", end=" ")
    for i in lst:
        print(i, end=" ")
    print()  
    print("No. of elements are:", len(lst))
lst = ["Air India", "Indigo", "Air Bus", "Quantas", "Masic Airlines"]
list_func(lst)
