import statistics

def read_data(filename):
    numbers = []

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()

                if line:  # якщо рядок не порожній
                    numbers.append(float(line))

        return numbers

    except FileNotFoundError:
        print("Помилка: файл не знайдено!")
        return []
