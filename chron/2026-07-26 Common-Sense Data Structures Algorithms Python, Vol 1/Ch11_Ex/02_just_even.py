
def just_even(arr_nums, arr_even_nums=None): # using [] for default parameter causes issues
    if arr_even_nums is None:
        arr_even_nums = []

    if len(arr_nums) >= 1 and arr_nums[0] % 2 == 0:
        arr_even_nums.append(arr_nums[0])

    if len(arr_nums) > 1:
        just_even(arr_nums[1:], arr_even_nums)

    return arr_even_nums
    

print(just_even([1,2,3,4,5]))
print(just_even([-1,-2,-3,-4,-5]))

print(just_even([1]))
print(just_even([2]))
print(just_even([]))

# 9:25 pm to 9:40 pm