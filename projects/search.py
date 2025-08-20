#Simple search algorithm 
list_numbers = [ 1, 20, 30, 40, 50]
list_strings = ["apple","banana","cherry","date","elderberry"]
two_D_list = [[list_numbers],[list_strings]]
print(two_D_list)
print(len(list_numbers))
n = int(input("Enter a number:"))
for i in range(5):
    if list_numbers[i] == n:
        print("Number found")
        break
else:
    print("Number not found")
    list_numbers.append(n)
    print(list_numbers)
    print(len(list_numbers))