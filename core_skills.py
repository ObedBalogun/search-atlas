import random


def create_random_numbers():
    '''
    numbers should be unique
    '''
    random_numbers = [random.randint(1, 20) for number in range(10)]
    return random_numbers


def filter_out_number_below_10():
    '''
    filter out numbers less than 10
    '''
    random_numbers = [random.randint(10, 20) for number in range(10)]
    return random_numbers

def return_numbers_less_than_ten(x):
    if x < 10:
        return x
    return None


def filter_using_filter():
    random_numbers = create_random_numbers()
    filter_out_less = [x for x in random_numbers if return_numbers_less_than_ten(x) ]
    # using lambda
    # filter_out_less = [filter(lambda x: x< 10,random_numbers)]

    return filter_out_less


filter_using_filter()
# list_comprehension_below_10 =
