#search for a number x in this tuple using loop:
#(1,4,9,16,25,36,49,64,81,100): tuple ()

nums=(1,4,9,16,25,36,49,64,81,100)
x=36

i=0
while i< len(nums):
    if (nums[i]==x):
        print("found at index:",i)
        break
    i=i+1                           #or i+=1
else:
    print("not found")
