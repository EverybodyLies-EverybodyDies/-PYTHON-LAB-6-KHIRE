import statistics

def calculate_statistics(numbers):
    stats = {
        "Середнє": statistics.mean(numbers),
        "Медіана": statistics.median(numbers),
        "Мінімум": min(numbers),
        "Максимум": max(numbers)
    }

    return stats

def save_results(filename, stats):
    with open(filename, 'w', encoding='utf-8') as file:
        file.write("Статистичні показники\n")
        file.write("----------------------\n")

        for key, value in stats.items():
            file.write(f"{key}: {value}\n")