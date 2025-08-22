def sum_even_odd():
    nums = input("Enter numbers separated by spaces: ")
    nums_list = [int(x) for x in nums.split()]
    even_sum = sum(x for x in nums_list if x % 2 == 0)
    odd_sum = sum(x for x in nums_list if x % 2 != 0)
    return even_sum, odd_sum

# Example usage:
even, odd = sum_even_odd()
print(f"Sum of even numbers: {even}")
print(f"Sum of odd numbers: {odd}")
student1 = SRU_Student("Anognya Reddy", "2403A52244", "CSE-AIML")
student1.Student_Data()

student2 = SRU_Student("Dhruva", "2403A5555", "CSE-AIML")
student2.Student_Data()