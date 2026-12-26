numbers = list(map(int, input("Enter the numbers separated by spaces: ").split()))

even_numbers = [num for num in numbers if num % 2 == 0]

if even_numbers:
    print("Largest even number:", max(even_numbers))
    print("Smallest even number:", min(even_numbers))
else:
    print("No even numbers found.")
