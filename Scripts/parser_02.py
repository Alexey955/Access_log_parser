import re
import json

def parse_access_log_02(input_filename, output_filename, json_file):
    log_pattern = re.compile(r'(\d{2}:\d{2}:\d{2}.\d{6} \d{2}.\d{2}.\d{4})\t(.*?)\t(.*?)\t(.*?)$')

    with open(json_file, 'r', encoding='utf-8') as file_01:
        expressions = json.load(file_01)

    with open(input_filename, 'r', encoding='utf-8') as file_02:
        for line in file_02:
            match_01 = log_pattern.search(line)
            
            if match_01:
                time_str, method, request, status = match_01.groups()

                #if int(status) >= 400: continue
                
                found_match = False
                for expression in expressions:
                    expression_str = expression.replace("\\\\", "\\")
                    expression = re.compile(fr'{expression_str}')
                    
                    match_02 = expression.search(request)
                    if match_02:
                        found_match = True
                        break
                
                if not found_match:
                    with open(output_filename, "a", encoding='utf-8') as file_03:
                        file_03.write(f"{time_str}\t{method}\t{request}\t{status}\n")
            else:
                print(f"Пропущена строка из-за неверного формата: {line.strip()}")

if __name__ == "__main__":
    parse_access_log_02(input_filename, output_filename, json_file) # type: ignore
