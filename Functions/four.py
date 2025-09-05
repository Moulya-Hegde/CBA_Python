def second_largest(numbers):
    unique_nums = list(set(numbers))  # remove duplicates
    unique_nums.sort(reverse=True)
    if len(unique_nums) < 2:
        return None
    return unique_nums[1]


print("Second largest:", second_largest([10, 20, 4, 45, 99, 99]))
