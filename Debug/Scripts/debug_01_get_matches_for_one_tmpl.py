import re
import json

def get_matches_for_one_tmpl(input_filename, output_filename, expression):

    expression = re.compile(fr'{expression}')

    log_pattern = re.compile(r'(\d{2}:\d{2}:\d{2}.\d{6} \d{2}.\d{2}.\d{4})\t(.*?)\t(.*?)\t(.*?)$')

    with open(input_filename, 'r', encoding='utf-8') as file_02:
        for line in file_02:
            match_01 = log_pattern.search(line)
            
            if match_01:
                time_str, method, request, status = match_01.groups()
                
                match_02 = expression.search(request)
                if match_02:
                    with open(output_filename, "a", encoding='utf-8') as file_03:
                        file_03.write(f"{time_str}\t{method}\t{request}\t{status}\n")
                    continue
            else:
                print(f"Пропущена строка из-за неверного формата: {line.strip()}")

if __name__ == "__main__":
    get_matches_for_one_tmpl(input_filename, output_filename, json_file) # type: ignore
