n = int(input("Enter the number of elements: "))
region =set()
while n>0:
    state = input ("Enter the region name:")
    region.add(state)
    n= n-1

result = sorted(region)
print("the sorted region name is:"+str(result))