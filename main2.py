keypad = {
    2 : "abc",
    3 : "def",
    4 : "ghi",
    5 : "jkl",
    6 : "mno",
    7 : "pqrs",
    8 : "tuv",
    9 : "wxyz"
}

def keypad_combinations(nums, current = ""):
    if len(nums) == 0:
        print(current)
        return
    
    digit = nums[0]

    for letter in keypad[digit]:
        keypad_combinations(nums[1:], current + letter)

nums = [4 , 3 , 4]
keypad_combinations(nums)