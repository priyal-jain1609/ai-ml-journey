# *args tuple, **kwargs dictionary, lambda chhota function, map har item par kaam, filter condition wale rakhta hai.
def total_marks(*marks):
    print(marks)
    return sum(marks)

print(total_marks(80, 90, 70))
print(total_marks(50, 60))


def show_profile(**details):
    print(details)

show_profile(name="Priyal", city="Pushkar", skill="Python")
show_profile(name="Asha", salary=70000)


numbers = [10, 25, 30, 45, 50]

double = list(map(lambda number: number * 2, numbers))
print(double)

big_numbers = list(filter(lambda number: number > 30, numbers))
print(big_numbers)

squares = [number * number for number in numbers if number > 30]
print(squares)