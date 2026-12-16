class Matrix:
    def count_even_in_matrix(self, matrix):
        # Count the even numbers in the matrix.
        return sum(1 for row in matrix for number in row if number % 2 == 0)
           

    def flatten(self, matrix):
        # Put all values in one list. The matrix is a list of rows (only one level of nesting).
        return [item for row in matrix for item in row]

    def transpose(self, matrix):
        # Swap the rows and columns. All rows have the same length.
        return [list(row) for row in zip(*matrix)]

    def find_pairs_with_sum(self, numbers, target):
        # Return pairs of numbers that add up to target.
        # Each pair keeps the order of the list: (earlier number, later number).
        pairs = []
        for i, first in enumerate(numbers):
            for second in numbers[i + 1:]:
                if first + second == target:
                    pairs.append((first, second))
        return pairs

    def classify_numbers(self, numbers):
        # Group the numbers as negative, zero, or positive.
        # Return a dict with all three keys, even when a group is empty.
        result = {
            "negative": [],
            "zero": [],
            "positive": [],
        }
        for number in numbers:
            if number < 0:
                result["negative"].append(number)
            elif number == 0:
                result["zero"].append(number)
            else:
                result["positive"].append(number)

        return result

    def first_negative_per_row(self, matrix):
        # For each row return its first negative number, or None if the row has none.
        # break inside the inner loop leaves only the inner loop - the outer loop goes on to the next row.
        result = []
        for row in matrix:
            for number in row:
                if number < 0:
                    result.append(number)
                    break

            else:
                result.append(None)
    
        return result


    def find_in_matrix(self, matrix, target):
        # Return (row, column) of the first occurrence of target, searching row by row, or None if missing.
        # break would leave only the inner loop - use return (or a flag) to stop both loops.
        for row_idx, row in enumerate(matrix):
            for col_idx, value in enumerate(row):
                if value == target:
                    return (row_idx, col_idx)
        return None

    def sum_valid_numbers(self, texts):
        # Add the texts that are valid integers (int(text)) and skip the others.
        # Put try/except ValueError inside the loop, so one bad value does not stop the whole loop.
        total = 0
        for text in texts:
            try:
                total += int(text)
            except ValueError:
                pass
        return total
    
