"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


#TODO (student): define your EXPECTED_BAKE_TIME (required) and PREPARATION_TIME (optional) constants below.


#TODO (student): Remove 'pass' and complete the 'bake_time_remaining()' function below.
EXPECTED_BAKE_TIME = 40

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

    # EXPECTED_BAKE_TIME = 10
    bake_time_remaining = EXPECTED_BAKE_TIME - elapsed_bake_time
    return bake_time_remaining


#TODO (student): Define the 'preparation_time_in_minutes()' function below.
# To avoid the use of magic numbers (see: https://en.wikipedia.org/wiki/Magic_number_(programming)), you should define a PREPARATION_TIME constant.
# You can do that on the line below the 'EXPECTED_BAKE_TIME' constant.
# This will make it easier to do calculations, and make changes to your code.

PREPARATION_TIME = 5
def preparation_time_in_minutes(number_of_layers):
    """Calculate preparation_time_in_minutes - time put in preparation.

        Parameters:
        number_of_layers (int): total number if layers and prepped to be used

        Returns:
        int: The preparation time (in minutes) derived from calaculation of number         of layers and time taken by each layer

        Function that takes the number of layers and the time taken for each                 layer, multiplies them to get hte preparation time in mins.
    """
    preparation = number_of_layers * 2
    return preparation
    

#TODO (student): define the 'elapsed_time_in_minutes()' function below.
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate elapsed_time_in_minutes - elapsed time of baking in mins.

        Parameters:
        number_of_layers (int): total number if layers and prepped to be used
        elapsed_bake_time : The baking time already elapsed.

        Returns:
        int: The elapsed time (in minutes) derived from calaculation of elapsed             time.

        Function that takes the actual minutes the lasagna has been in the oven             and        the prepped time and returns the total elapsed time.
    """
    elapsed_time = (number_of_layers * 2) + elapsed_bake_time
    return elapsed_time

# TODO (student): Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)
