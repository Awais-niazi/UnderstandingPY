nums = [2, 7, 11, 15]
target = 9
# expected output: True  (because 2 + 7 = 9)

for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[i] + nums[j] == target:
            print(f'{nums[i]}, {nums[j]}') 
        else:
          print('not done')
#---------TIME COMPLEXITY O(n2) ~ WORST --------------


nums = [2, 7, 11, 15]
target = 9
# expected output: True  (because 2 + 7 = 9)

for i in range(len(nums)):
    current =  target - i 
    if current in nums:
        print(f'{i}, {current}')
#---------TIME COMPLEXITY O(n) ~ PERFECT --------------

def unique (lst):
    seen = {}
    result = []
    for item in lst:
        if item not in seen:
            seen[item] = True
            result.append(item)
    return result
        

nums = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 2]
output = unique(nums)
print(output)


