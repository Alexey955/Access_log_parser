import requests

from datetime import datetime

INFLUX_URL = 'http://172.30.1.195:8086/write'
DB_NAME = 'mydb'  # Замените на имя вашей базы данных
AUTH = ('admin', 'admin123')

def send_metric(measurement, tags, fields, timestamp=None):
    tag_str = "," + ",".join(f"{k}={v}" for k, v in tags.items()) if tags else ""
    
    field_str = ",".join(
        f"{k}={f"\"{v}\"" if isinstance(v, str) else v}" for k, v in fields.items()
    )
    
    timestamp_str = f" {int(timestamp)}" if timestamp else ""

    line_protocol = f"{measurement}{tag_str} {field_str}{timestamp_str}"
    
    params = {'db': DB_NAME}
    
    headers = {'Content-Type': 'text/plain; charset=utf-8'}

    try:
        response = requests.post(
            INFLUX_URL,
            params=params,
            headers=headers,
            data=line_protocol,
            auth=AUTH
        )
        response.raise_for_status()
        print(f"Метрика успешно отправлена. Статус: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при отправке метрики: {e}")

if __name__ == "__main__":
    send_metric(measurement, tags, fields, timestamp) # type: ignore