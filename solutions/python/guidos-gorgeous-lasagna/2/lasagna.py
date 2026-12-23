"""Lasagna-making module"""

EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2

def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    time = EXPECTED_BAKE_TIME - elapsed_bake_time
    return time

def preparation_time_in_minutes(number_of_layers):
    """Calculate the preparation time in minutes.

    Parameters:
        number_of_layers (int): Number of layers for lasagna.

    Returns:
        int: Total number of minutes for preparation.

    The function takes the total number of layers and multiplies it by the time required to
    prepare a single layer (in minutes).
    """
    preparation_time = PREPARATION_TIME * number_of_layers
    return preparation_time

def elapsed_time_in_minutes(number_of_layers, oven_time):
    """Calculates how many minutes remain until it is fully cooked.

    Parameters:
        number_of_layers (int): Number of layers for lasagna.
        oven_time (int): How many minutes in the oven.

    Returns:
        int: Total number of minutes spent on cooking.

    Function calculates the number of minutes spent preparing the layers and adds this to
    the time the lasagna spends in the oven.
    """
    total_time = preparation_time_in_minutes(number_of_layers) + oven_time
    return total_time
