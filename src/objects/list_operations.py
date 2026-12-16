class NumberList:
    def __init__(self, numbers=None):
        # Save numbers or an empty list in self.numbers.
        self.numbers = list(numbers) if numbers is not None else []

    def find_max(self):
        # Raise ValueError if self.numbers is empty.

        # Return the largest number.
        if not self.numbers:
            raise ValueError("numbers must not be empty")
        largest = self.numbers[0]
        for number in self.numbers[1:]:
            if number > largest:
                largest = number

        return largest

    def find_min(self):
        # Raise ValueError if self.numbers is empty.

        # Return the smallest number.
        if not self.numbers:
            raise ValueError("numbers must not be empty")
        smallest = self.numbers[0]        
        for number in self.numbers[1:]:
            if number < smallest:
                smallest = number
        return smallest
    

    def average(self):
        # Raise ValueError if self.numbers is empty.

        # Return the average of the numbers.
        if not self.numbers:
            raise ValueError("number must not be empty")
        return sum(self.numbers) / len(self.numbers)

    def reverse(self):
        # Return the numbers in reverse order.
        return self.numbers[::-1]

    def remove_duplicates(self):
        # Return the numbers without duplicates and keep their order.
        return list(dict.fromkeys(self.numbers))

    def filter_even(self):
        # Return only the even numbers.
        return [n for n in self.numbers if n % 2 == 0]

    def sort_descending(self):
        # Return the numbers from largest to smallest.
        return sorted(self.numbers, reverse=True)

    def index_of(self, value):
        # Return the first index of value or -1 if it is missing.
        try:
            return self.numbers.index(value)
        except ValueError:
            return -1
