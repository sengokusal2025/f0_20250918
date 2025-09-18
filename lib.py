"""
ライブラリ関数群
乱数生成Function Block f0用のユーティリティ関数を提供
"""

import random
import csv
import os
from typing import List


def generate_random_numbers(count: int = 5, min_val: int = 0, max_val: int = 999) -> List[int]:
    """
    Generate a list of random integers

    Args:
        count: Number of random numbers to generate (default: 5)
        min_val: Minimum value (default: 0)
        max_val: Maximum value (default: 999)

    Returns:
        List of random integers
    """
    if count < 1:
        raise ValueError("Count must be 1 or greater")

    return [random.randint(min_val, max_val) for _ in range(count)]


def save_data_to_csv(data: List[int], filepath: str) -> None:
    """
    Save random number list to CSV file

    Args:
        data: List of integers to save
        filepath: Output file path
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['data'])
        for number in data:
            writer.writerow([number])


def load_data_from_csv(filepath: str) -> List[int]:
    """
    Load data from CSV file

    Args:
        filepath: CSV file path

    Returns:
        List of integers from the file

    Raises:
        FileNotFoundError: If file doesn't exist
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")

    data = []
    with open(filepath, 'r', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)  # Skip header row
        for row in reader:
            if row:  # Skip empty rows
                data.append(int(row[0]))

    return data


def print_data_to_stdout(filepath: str) -> None:
    """
    Print CSV file contents to stdout

    Args:
        filepath: CSV file path
    """
    try:
        data = load_data_from_csv(filepath)
        print("data")
        for number in data:
            print(number)
    except FileNotFoundError as e:
        print(f"Error: {e}")


def write_abstract_function(filepath: str) -> None:
    """
    Write abstract function representation to file

    Args:
        filepath: Output file path for func.txt
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write('y=f0()')