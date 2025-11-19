from influx_debug_01 import send_metric
from datetime import datetime
import re

def send_to_influx(input_filename):
    log_pattern = re.compile(r'(\d{2}:\d{2}:\d{2}.\d{6} \d{2}.\d{2}.\d{4})\t(.*?)\t(.*?)\t(.*?)$')

    with open(input_filename, 'r', encoding='utf-8') as file_02:
        for line in file_02:
            match_01 = log_pattern.search(line)
            
            if match_01:
                time_str, method, request, status_code = match_01.groups()
                
                # 21:06:59.510562 29.10.2025	GET	/avatars/{guid}
                #time_str = "22:06:59.510562 29.10.2025"
                time_format = "%H:%M:%S.%f %d.%m.%Y"
                dt_object = datetime.strptime(time_str, time_format)
                #epoch_seconds = int(dt_object.timestamp())
                epoch_seconds_float = dt_object.timestamp()
                timestamp_nanoseconds = int(epoch_seconds_float * (10**9))

                send_metric(
                    measurement='requests',
                    tags={'method': f"{method}", 'uri': f"{request}", 'code': f"{status_code}"},
                    fields={'count': 1}, 
                    timestamp=timestamp_nanoseconds 
                )

            else:
                print(f"Пропущена строка из-за неверного формата: {line.strip()}")

if __name__ == "__main__":
    send_to_influx(input_filename, output_filename, json_file) # type: ignore
