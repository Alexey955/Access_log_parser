import re
from datetime import datetime

def parse_access_log_01(input_filename, output_filename):
    log_pattern = re.compile(r'(\d{4}/\d{2}/\d{2} \d{2}:\d{2}:\d{2}\.\d{6}).*access: \"(.*?) (.*?) HTTP/\d.\d\" (.*?) ')

    with open(input_filename, 'r', encoding='utf-8') as file_01:
        for line in file_01:
            match = log_pattern.search(line)
            if match:
                time_str, method, request, status = match.groups()

                dt_object = datetime.strptime(time_str, "%Y/%m/%d %H:%M:%S.%f")
                formatted_time = dt_object.strftime("%H:%M:%S.%f %d.%m.%Y")

                with open(output_filename, "a") as file_02:
                    file_02.write(f"{formatted_time}\t{method}\t{request}\t{status}\n")

if __name__ == "__main__":
    parse_access_log_01(input_filename, output_filename) # type: ignore
