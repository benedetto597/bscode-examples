def two_sum(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return left, right
        if s < target:
            left += 1
        else:
            right -= 1
    return None


if __name__ == "__main__":
    nums = [1, 3, 4, 6, 8, 9]
    print(two_sum(nums, 10))
