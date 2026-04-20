#Part 1

#1:
def greet_user(user: str, message: str = 'Nice to meet you!') -> str:
    return f'Hello, {user}. {message}'

print(greet_user('Messi','Welcome'))
print(greet_user('Messi'))


#2:
def calculate_power(num: int, power: int=2) -> int:
    return f'{num} ** {power} = {num**power}'

print(calculate_power(5))


#3 Create a function to calculate price including tax. Tax should have a default value.:
def calculate_price(price: int | float, tax=50) -> float:
    return f'Total price: {price + ((price*tax)/100)}'

print(calculate_price(25))


#4 Write a function that introduces a person with name, age, and optional country.

def user_info(name: str, age: int, country: str='Russia'):
    return f'Name: {name}\nAge: {age}\nCountry: {country}'

print(user_info('Turan', 18, 'Aze'))
print(user_info('Turan', 18))


#5 Create a function that multiplies up to three numbers, with defaults for missing values.

def multiply_nums(num_1: int=1, num_2: int=2, num_3: int=3) -> str:
    return f'{num_1} * {num_2} * {num_3} = {num_1 * num_2 * num_3}'

print(multiply_nums(4, 5, 6))
print(multiply_nums())


#Part 2:

#6: Create a function to process an order with item name, quantity, and optional discount.

def get_product(item: str, quantity: int, discount: int=20) -> str:
    return f'You have chosen the item: {item.capitalize()}\nQuantity - {quantity}\nDiscount - {discount}%'

print(get_product('Messi', 3))
print(get_product('Messi', 3, 15))


#7 Write a function that stores student info with name, grade, and optional school.
def get_user_info(name: str, grade: str, school: int=590):
    return f'{name} is studying at {school} school and hes grade is {grade}'

print(get_user_info('Anton', 'C'))


#8: Create a function to calculate rectangle area with optional width.

def calculate_rectangle_area(length, width=3):
    s = length * width
    return s

print(calculate_rectangle_area(5))


#9: 9. Write a login function that includes an optional "remember me" flag.

def get_login(login, remember_me=False):
    return f'Login: {login}, Remeber me: {remember_me}'

print(get_login('Admin123', True))
print(get_login('Admin123'))


#10. Create a shipping cost calculator with optional destination type and express flag.

    
def shipping_cost(price, destination='Moscow', express=False):
    return f'Price - {price}\nDestination - {destination}\nExpress - {express}'

print(shipping_cost(2500, 'Saint-P'))


#11. Write a function that sums any number of numbers.

def sum_nums(*nums):
    total = 0
    for num in nums:
        total+=num
    return f'Total: {total}'

print(sum_nums(1, 2, 3, 4, 5, 6))


#12. Create a function that finds the maximum value from given inputs.
def find_max_value(*nums):
    return max(nums)

print(find_max_value(324, 53453, 354345, 34534)) 


#13. Write a function that concatenates multiple strings into one.

def concatenate_strings_into_one(*words):
    result = ''
    for word in words:
        result+=word
    return f'Combined words: {result}'

print(concatenate_strings_into_one('Messi', 'Is', 'The', 'Best'))


#14. Create a function that calculates the average of numbers.
def calculate_average(*nums):
    return f'Average: {sum(nums) / len(nums)}'

print(calculate_average(5, 4, 3, 5, 3, 4, 5, 6))


#15. Write a function that counts how many even numbers are provided.
def count_even_nums(*nums):
    count = 0
    for num in nums:
        if num%2==0:
            count+=1
    return f'{count} - Even numbers'

print(count_even_nums(3, 543, 234, 543, 645, 645765, 756, 756, 867, 876, 4564))



#Part 3

#16. Write a function that prints all key-value pairs passed to it.

def print_key_value_pairs(**kwargs):
    for key, value in kwargs.items():
        print(f'{key}: {value}')

print_key_value_pairs(Name='Turan', Age=18)


#17. Create a function that builds and returns a user profile from keyword arguments.

def get_user_profile(**kwargs):
    return kwargs

print(get_user_profile(Name='Turan', City='Baku'))


#18. Write a function that formats an address from keyword inputs.


def formats_an_adress(**kwargs):
    return f'{kwargs['street']}, {kwargs['city']}, {kwargs['country']}'

print(formats_an_adress(
    street='Salam',
    city='Tbilisi',
    country='Zembawa'
))


#19. Create a function that calculates total price from named items.

def calculate_total_price(**kwargs):
    return sum(kwargs.values())

print(calculate_total_price(banana=100, apple=200, pineapple=45))


#20. Write a function that filters and returns only values greater than a certain number.


CERTAIN_NUMBER = 40

def filter_smth(**kwargs):
    for key, value in kwargs.items():
        if value > CERTAIN_NUMBER:
            print(key, value)
 
filter_smth(num1=45, num2=34, num3=5, num4=345, num5=4)



#Part 5:
#21. Create a function that accepts required positional arguments, default values, unlimited positional arguments, and keyword arguments. Print all received values clearly.

def get_variety(name, age=18, *args, **kwargs):
    
    print(f'Name: {name}')
    print(f'Age: {age}')
    print(f'Args: {args}')
    print('Kwargs:')
    for key, value in kwargs.items():
        print(f'Key - {key}, Value - {value}')

get_variety('Turan', 12, 43, 53, 645, 756, a=43, b=65, c=43)

print('------------------------------------------------------------')

#22: Build a shopping function that accepts a cart owner, multiple items, optional discount, and item prices as keyword arguments.
def shopping_function(cart_owner: str, *args, discount: int=20, **kwargs) -> str:
    
    print(f'Cart owner - {cart_owner}')
    print(f'Items - {args}')
    print(f'Discount - {discount}%')
    
    
    total = 0
    
    for key, value in kwargs.items():
        print(f'Item: {key}. Price - {value}$')
        total+=value

    disc = total * (discount/100)
    final_price = total - disc
    
    print(f'Total: {total}$')
    print(f'Final price: {final_price}$')
    
    
    

shopping_function('Turan', 'TV', 'Boots', 'Ball', discount=20, TV=50, Boots=35, Ball=12)




print('--------------------------------------------------')


#23. Create a function for student grades that accepts name, multiple grades, optional average calculation, and extra info.

def get_info_about_student(name, *grades, avg_calculation=True, extra_info=None):
    
    if avg_calculation and grades:
        avg = sum(grades) / len(grades)
        
    return f'Student name: {name}\nGrades: {grades}\nAverage calculation - {avg}\nExtra info: {extra_info}'

print(get_info_about_student('Turan', 4, 5, 3, 5, 2, 5, avg_calculation=True, extra_info='He is studying math!'))



print('--------------------------------')

#25. Create a restaurant order function that accepts table number, multiple dishes, optional tip, and extra charges.

def restaraunt_order(table_number: int, *dishes: str,tip: int=50, service: int=20, **kwargs) -> str:
    
    print(f'Table: {table_number}')
    
    print(f'Orders - {dishes}')
    print()
    
    total = 0
    
    for key, value in kwargs.items():
        print(f'Order: {key}')
        print(f'Price - {value}$')
        
        print()
        total+=value
    
    
    print(f'Tip - {tip}$')
    print(f'Service - {service}$')
        
    final_price = total + tip + service
    print()
    
    return f'Final price - {final_price}$'

print(restaraunt_order(5, 'Pizza', 'Burger', 'Soda', Pizza=20, Burger=15, Soda=5))

print('-------------------------------------')

#bonus
#26
def sum_only_numeric_values(*args):
    
    total = 0
    for value in args:
        if type(value) == int or type(value) == float:
            total+=value
    
    return f'Total - {total}'

print(sum_only_numeric_values('Ananas', 50, 'Banana', True, 17))
        
    
    
#28. Write a function that requires at least two positional arguments but allows more.

def get_arguments(first: int, second: int, *args: int) -> tuple:
    
    return first, second, args

print(get_arguments(10, 20, 30, 40, 50, 60, 70))


print('-------------------------------------------')

#29 Build a flexible calculator that performs different operations based on input.

def flexible_calculator(*nums, operation):
    
    if not nums:
        return 'No numbers'
    
    minus = nums[0]
    multiplication = 1
    division = nums[0]
    
    final_result = 0
    
    if operation == '+':
        final_result = sum(nums)
    elif operation == '-':
        for num in nums[1:]:
            minus-=num
        final_result = minus
        
    elif operation == '*':
        for num in nums:
            multiplication*=num
        final_result = multiplication
    
    elif operation == '/':
        try:
            for num in nums[1:]:
                division/=num
            final_result = division
        except ZeroDivisionError:
            print('Сannot be divided by 0!')
            
    else:
        return 'Invalid operation!'
        
    return final_result
            
            
print(flexible_calculator(3, 4, 5, operation='+'))
print(flexible_calculator(3, 4, 5, operation='-'))
print(flexible_calculator(3, 4, 5, operation='*'))
print(flexible_calculator(3, 4, 5, operation='/'))
        
        
        
#30. Create a function that combines all argument types, validates inputs, and raises custom errors.


def combined_argument_types(first, second, *args, **kwargs):
    try:
        
        total = first + second
        
        for arg in args:
            total+=arg
            
        for kw in kwargs.values():
            total+=kw
            
        return total
    
    except TypeError:
        return 'Must be numbers!'

print(combined_argument_types(1, 2, 3, 4, 5,'8', 6, a=7))
print(combined_argument_types(1, 2, 3, 4, 5, 6, a=7))