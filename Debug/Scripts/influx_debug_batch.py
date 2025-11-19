import requests
from datetime import datetime
from typing import List, Dict, Any, Optional
import re

# --- Содержимое из influx_debug_batch_01.py ---
INFLUX_URL = 'http://172.30.1.195:8086/write'
DB_NAME = 'mydb' # Замените на имя вашей базы данных
AUTH = ('admin', 'admin123')

def escape_value(value: str, is_tag: bool = False) -> str:
    """Экранирует специальные символы в строках для Line Protocol."""
    if is_tag:
        # Для значений тегов: экранируем запятые, пробелы и знаки равенства
        value = value.replace(',', '\\,').replace(' ', '\\ ').replace('=', '\\=')
        return value
    else:
        # Для строковых значений полей: экранируем двойные кавычки и обратную косую черту
        return value

def format_line_protocol(measurement: str, tags: Optional[Dict[str, str]], fields: Dict[str, Any], timestamp: Optional[int] = None) -> str:
    """Форматирует одну метрику в строку Line Protocol с экранированием."""
    # Экранирование ключей и значений тегов
    if tags:
        # Убедимся, что ключи тегов тоже не содержат недопустимых символов (например, пробелов)
        escaped_tags = [
            f"{escape_value(k, is_tag=True)}={escape_value(v, is_tag=True)}"
            for k, v in tags.items()
        ]
        tag_str = "," + ",".join(escaped_tags)
    else:
        tag_str = ""

    # Форматирование полей
    field_str = ",".join(
        f"{k}={f"\"{v}\"" if isinstance(v, str) else v}" for k, v in fields.items()
    )

    timestamp_str = f" {int(timestamp)}" if timestamp else ""
    # Убедимся, что имя измерения (measurement) тоже экранировано
    escaped_measurement = escape_value(measurement, is_tag=True)

    return f"{escaped_measurement}{tag_str} {field_str}{timestamp_str}"


def write_metrics(metrics: List[str]):
    """Отправляет список метрик в InfluxDB одним пакетным запросом."""
    line_protocol_data = "\n".join(metrics)
    params = {'db': DB_NAME}
    headers = {'Content-Type': 'text/plain; charset=utf-8'}
    try:
        response = requests.post(
            INFLUX_URL,
            params=params,
            headers=headers,
            data=line_protocol_data,
            auth=AUTH
        )
        # В случае ошибки выводим код состояния и тело ответа
        if response.status_code != 204: # 204 No Content - это успешный ответ для записи
             print(f"Ошибка при отправке пакета метрик. Статус: {response.status_code}")
             print(f"Тело ответа сервера: {response.text}") # Это покажет причину
             response.raise_for_status() # Вызовет исключение, если статус 4xx или 5xx

        #print(f"Пакет метрик успешно отправлен. Статус: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при отправке пакета метрик: {e}")

def send_to_influx_batch(input_filename, batch_size=1000):
    log_pattern = re.compile(r'(\d{2}:\d{2}:\d{2}.\d{6} \d{2}.\d{2}.\d{4})\t(.*?)\t(.*?)\t(.*?)$')
    metrics_batch = []
    processed_lines = 0
    with open(input_filename, 'r', encoding='utf-8') as file_02:
        for line in file_02:
            match_01 = log_pattern.search(line)
            if match_01:
                time_str, method, request, status_code = match_01.groups()
                # Форматирование времени в наносекунды Epoch time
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
    pass
