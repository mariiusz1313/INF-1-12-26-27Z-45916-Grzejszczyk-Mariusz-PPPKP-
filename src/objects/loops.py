class LoopOperations:
    def sum_to(self, number):
        # Add the numbers from 1 to number.
        # For number below 1 there is nothing to add, so return 0.
        return sum(range(1, number + 1))

    def factorial(self, number):
        # Raise ValueError if number is negative.

        # Multiply the numbers from 1 to number.
        if number <0:
            raise ValueError("number must be non-negative")
        result = 1
        for i in range(1, number + 1):
            result *= i
        return result    


    def count_down(self, number):
        # Return the numbers from number down to 1.
        # For number below 1 return an empty list.
        return list(range(number, 0, -1))

    
    def count_digits(self, number):
        # Count the digits without the sign.
        return len(str(abs(number)))

    def multiplication_table(self, number, limit=10):
        # Return the first limit multiples of number.
        # For limit below 1 return an empty list.
        return [number * i for i in range(1, limit + 1)]

    def sum_even(self, number):
        # Add the even numbers from 1 to number.
        # For number below 2 there is nothing to add, so return 0.
        return sum(range(2, number + 1, 2))

    def fibonacci(self, count):
        # Return the first count numbers in the Fibonacci sequence.
        # For count below 1 return an empty list.
        result = []
        a, b = 0, 1
        for _ in range(count):
            result.append(a)
            a, b = b, a + b
        return result

    def sum_until_zero(self, numbers):
        # Add the numbers in order and stop at the first 0 (use break). Numbers after the 0 are ignored.
        total = 0
        for number in numbers:
            if number == 0:
                break
            total += number
        return total

    def sum_skipping_negatives(self, numbers):
        # Add the numbers, skipping every negative one (use continue).
        total = 0
        for number in numbers:
            if number < 0:
                continue
            total += number
        return total

    def is_prime(self, number):
        # Return True if number is prime. Numbers below 2 are not prime.
        # Use for/else: break when you find a divisor; the else block runs only if the loop did not break.
        if number < 2:
            return False
        for divisor in range(2, int(number ** 0.5) + 1):
            if number % divisor == 0:
                break
        else:
            return True
        return False

    def positions_of(self, values, target):
        # Return the indexes where target appears in values (use enumerate to get index and value together).
        return [index for index, value in enumerate(values) if value == target]
        

    def add_pairwise(self, first, second):
        # Return the sums of elements at the same position (use zip). zip stops at the shorter sequence.
        return [a + b for a, b in zip(first, second)]

    def keys_above(self, scores, threshold):
        # Return the keys whose value is greater than threshold, in dict order (loop over scores.items()).
        return [key for key, value in scores.items() if value > threshold]
        
