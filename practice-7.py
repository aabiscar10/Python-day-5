#search for a number x in this tuple using for loop
#nums=(1,4,9,16,25,36,49,64,81)
#linear search

nums=(1,4,9,16,25,36,49,64,81)
a=int(input("enter a number to search: "))
index=0
for num in nums:
    if num==a:
        print("number found",index)
        break
    index+=1
else:
    print("number not found")
