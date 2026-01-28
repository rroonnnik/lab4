import csv
import json

INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"

def task() -> None:
    # Считаем содержимое CSV-файла
    with open(INPUT_FILENAME, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)  # Автоматически берёт заголовки как ключи
        data = list(reader)         # Превращаем все строки в список словарей


    # Сериализуем в файл с отступами 4 пробела
    with open(OUTPUT_FILENAME, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

if __name__ == '__main__':
    # Нужно для проверки
    task()

    with open(OUTPUT_FILENAME) as output_f:
        for line in output_f:
            print(line, end="")
