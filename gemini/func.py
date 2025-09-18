import argparse
import os
from lib import generate_random_numbers, save_data_to_csv, write_func_representation

def main():
    parser = argparse.ArgumentParser(description='Generate random numbers and save them to a CSV file.')
    parser.add_argument('-o', '--output', type=str, required=True, help='Output folder for data.csv')
    parser.add_argument('-n', '--num', type=int, default=5, help='Number of random numbers to generate')
    args = parser.parse_args()

    # Create output directory if it doesn't exist
    os.makedirs(args.output, exist_ok=True)

    # Generate random numbers
    random_data = generate_random_numbers(args.num)

    # Save data to CSV
    csv_path = os.path.join(args.output, 'data.csv')
    save_data_to_csv(random_data, csv_path)

    # Write function representation
    # As per specification, func.txt is in the same directory as the script.
    script_dir = os.path.dirname(os.path.abspath(__file__))
    func_txt_path = os.path.join(script_dir, 'func.txt')
    write_func_representation(func_txt_path)

    print(f"Generated {args.num} random numbers and saved to {csv_path}")
    print(f"Wrote function representation to {func_txt_path}")

if __name__ == '__main__':
    main()
