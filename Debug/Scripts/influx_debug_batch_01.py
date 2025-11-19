import requests
from datetime import datetime
from typing import List, Dict, Any, Optional

INFLUX_URL = 'http://172.30.1.195:8086/write'
DB_NAME = 'mydb'  # Замените на имя вашей базы данных
AUTH = ('admin', 'admin123')

def format_line_protocol(measurement: str, tags: Optional[Dict[str, str]], fields: Dict[str, Any], timestamp: Optional[int] = None) -> str:
    """Форматирует одну метрику в строку Line Protocol."""
    tag_str = "," + ",".join(f"{k}={v}" for k, v in tags.items()) if tags else ""
    
    field_str = ",".join(
        f"{k}={f"\"{v}\"" if isinstance(v, str) else v}" for k, v in fields.items()
    )
    
    timestamp_str = f" {int(timestamp)}" if timestamp else ""

    return f"{measurement}{tag_str} {field_str}{timestamp_str}"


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
        response.raise_for_status()
        #print(f"Пакет метрик успешно отправлен. Статус: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при отправке пакета метрик: {e}")

if __name__ == "__main__":
    # Пример использования (можно удалить)
    # metric_line = format_line_protocol('test_measurement', {'tag1': 'value1'}, {'field1': 100}, int(datetime.now().timestamp() * 1e9))
    # write_metrics([metric_line])
    pass
