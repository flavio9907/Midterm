import random
random_numbers = []
for i in range(10):
    random_numbers.append(random.randint(1, 100))
# continue here

# go through the list and modify each element and we loop because we are modifying
for i in range(len(random_numbers)):

    # if the number is greater than 80 → replace with their negative value e.g 90 is -90
    if random_numbers[i] > 80:
        random_numbers[i] = -random_numbers[i]

    # if the number is lower than 40 → replace with the sum of digits e.g 39 is 12
    elif random_numbers[i] < 40:
        number = random_numbers[i]
        digit_sum = 0

        # calculate sum of digits, use % to egt the last digit then use // to remove last digit
        while number > 0:
            digit_sum += number % 10
            number = number // 10

        random_numbers[i] = digit_sum

# print final list
print(random_numbers)
