from influx_debug_batch_01 import format_line_protocol, write_metrics
from datetime import datetime
import re

def send_to_influx_batch(input_filename, batch_size=1000):
    log_pattern = re.compile(r'(\d{2}:\d{2}:\d{2}.\d{6} \d{2}.\d{2}.\d{4})\t(.*?)\t(.*?)\t(.*?)$')
    metrics_batch = []
    processed_lines = 0

    with open(input_filename, 'r', encoding='utf-8') as file_02:
        for line in file_02:
            match_01 = log_pattern.search(line)
            
            if match_01:
                time_str, method, request, status_code = match_01.groups()
                
                # Форматирование времени в наносекунды Epoch
                time_format = "%H:%M:%S.%f %d.%m.%Y"
                dt_object = datetime.strptime(time_str, time_format)
                timestamp_nanoseconds = int(dt_object.timestamp() * (10**9))

                # Формирование строки Line Protocol и добавление в пакет
                metric_line = format_line_protocol(
                    measurement='requests',
                    tags={'method': method, 'uri': request, 'code': status_code},
                    fields={'count': 1}, 
                    timestamp=timestamp_nanoseconds 
                )
                metrics_batch.append(metric_line)
                processed_lines += 1

                # Отправка пакета при достижении заданного размера
                if len(metrics_batch) >= batch_size:
                    write_metrics(metrics_batch)
                    metrics_batch = [] # Очистка пакета

            else:
                print(f"Пропущена строка из-за неверного формата: {line.strip()}")
        
    # Отправка оставшихся метрик после окончания файла
    if metrics_batch:
        write_metrics(metrics_batch)
        
    print(f"Всего обработано и отправлено метрик: {processed_lines}")

if __name__ == "__main__":
    # Аргументы input_filename, output_filename, json_file необходимо определить при запуске напрямую
    # Например:
    # input_filename = "C:/path/to/your/file.txt"
    # send_to_influx_batch(input_filename)
    pass
