nums = [ 10,20,60,50]
storded = True 

for i in range(len(nums)-1):
    if nums[i] > nums[i+1]:
        storded = False
        break #tumbaatmebhisikhsaktehosamjhe


if storded == True:
        print("list is sorted in ascending order")
        
else:
    print("list is not sorted in ascending order")