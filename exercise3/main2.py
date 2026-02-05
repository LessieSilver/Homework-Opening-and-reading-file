def merge_files_sorted(input_files, output_file):
    file_data = []
    for file_name in input_files:
        try:
            with open(file_name, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                file_data.append((file_name, len(lines), lines))
        except FileNotFoundError:
            print(f"Ошибка: файл '{file_name}' не найден!")
            return

    file_data.sort(key=lambda x: x[1])

    with open(output_file, 'w', encoding='utf-8') as out_f:
        for idx, (file_name, line_count, lines) in enumerate(file_data):
            out_f.write(f"{file_name}\n")
            out_f.write(f"{line_count}\n")

            out_f.writelines(lines)

            if idx < len(file_data) - 1 and lines and not lines[-1].endswith('\n'):
                out_f.write('\n')

input_files = ['file1.txt', 'file2.txt', 'file3.txt']
output_file = 'result.txt'

merge_files_sorted(input_files, output_file)
print(f"Файлы успешно объединены в '{output_file}'")