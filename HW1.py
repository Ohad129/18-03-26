def num_by_size(nums: list, n: int) -> int:
    """
    the function will return the number of the indexed number by size, and will skip duplicates
    :param nums:
    :param n:
    :return:
    """
    set_nums = set(nums)
    set_nums = list(set_nums)
    set_nums.sort(reverse=True)
    return set_nums[n - 1]

nums = [88, 100, 90, 95, 95, 97, 97, 99, 97, 99]
n =4

print(num_by_size(nums, n))