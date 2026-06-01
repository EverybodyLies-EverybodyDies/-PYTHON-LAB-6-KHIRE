import statistics
from read import read_data
from calculation import calculate_statistics, save_results

def main():
    input_file = "data.txt"
    output_file = "results.txt"

    numbers = read_data(input_file)

    if len(numbers) == 0:
        print("Немає даних для обробки.")
        return

    stats = calculate_statistics(numbers)

    print("Статистичні показники:")
    for key, value in stats.items():
        print(f"{key}: {value}")

    save_results(output_file, stats)

    print(f"\nРезультати збережено у файл '{output_file}'")

if __name__ == "__main__":
    main()