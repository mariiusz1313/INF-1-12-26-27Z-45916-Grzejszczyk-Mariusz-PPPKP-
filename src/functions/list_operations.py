def find_max(numbers):
    # Raise ValueError if numbers is empty.

    # Return the largest number.
    
    if not numbers:
        raise ValueError("numbers must not be empty")
    largest = numbers[0]
    for number in numbers[1:]:
        if number > largest:
            largest = number

    return largest





def find_min(numbers):
    # Raise ValueError if numbers is empty.

    # Return the smallest number.
    
    if not numbers:
        raise ValueError("numbers must not be empty")
    smallest = numbers[0]
    for number in numbers[1:]:
        if number < smallest:
            smallest = number
    return smallest
    






def average(numbers):
    # Raise ValueError if numbers is empty.

    # Return the average of the numbers.
   if not numbers:
       raise ValueError("number must not be empty")
   return sum(numbers) / len(numbers)







def reverse_list(numbers):
    # Return the numbers in reverse order.
    return numbers[::-1]





def remove_duplicates(numbers):
    # Return the numbers without duplicates and keep their order.
    return list(dict.fromkeys(numbers))
    




def filter_even(numbers):
    # Return only the even numbers.
    return [n for n in numbers if n % 2 == 0]
    





def sort_descending(numbers):
    # Return the numbers from largest to smallest.
    return sorted(numbers, reverse=True)
    



    


def index_of(numbers, value):
    # Return the first index of value or -1 if it is missing.
    try:
        return numbers.index(value)
    except ValueError:
        return -1

