
def count_chars(arr_strs):
    if len(arr_strs) == 0:
        return 0
    if len(arr_strs) == 1:
        return len(arr_strs[0])
    
    return count_chars(arr_strs[0]) + count_chars(arr_strs[1:])



print(count_chars(["ab", "c", "def", "ghij"]))
print(count_chars(["ab"]))
print(count_chars([]))


# about 9:15 pm to 9:25 pm