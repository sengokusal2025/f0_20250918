import random
import csv
import os

def generate_random_numbers(num=5):
    """
    Generates a list of random integers.

    Args:
        num (int): The number of random integers to generate. Defaults to 5.

    Returns:
        list: A list of random integers.
    """
    return [random.randint(0, 1000) for _ in range(num)]

def save_data_to_csv(data, output_path):
    """
    Saves a list of data to a CSV file.

    Args:
        data (list): The data to save.
        output_path (str): The path to the output CSV file.
    """
    with open(output_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['data'])
        for item in data:
            writer.writerow([item])

def load_data_from_csv(file_path):
    """
    Loads data from a CSV file.

    Args:
        file_path (str): The path to the CSV file.

    Returns:
        list: The data loaded from the CSV file.
    """
    data = []
    with open(file_path, 'r') as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip header
        for row in reader:
            data.append(int(row[0]))
    return data

def print_data(data):
    """
    Prints a list of data to the console.

    Args:
        data (list): The data to print.
    """
    for item in data:
        print(item)

def write_func_representation(file_path):
    """
    Writes the abstract function representation to a file.

    Args:
        file_path (str): The path to the output file.
    """
    with open(file_path, 'w') as f:
        f.write('y=f0()')
