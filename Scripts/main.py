from parser_01 import parse_access_log_01
from parser_02 import parse_access_log_02
from parser_03 import parse_access_log_03
import os
from datetime import datetime

"""
#01. Форматируем: Дата; Метод; Запрос; Статус
input_filename_01 = 'C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Sources/access_2025-11-07.log'
output_filename_01 = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Results/result_01.txt"

try: os.remove(output_filename_01)
except FileNotFoundError: pass

parse_access_log_01(input_filename_01, output_filename_01)


"""
#02. Исключаем лишние запросы
input_filename_02 = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Results/result_01.txt"
output_filename_02 = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Results/result_02.txt"
json_file_02 = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Configs/parser_02.json"

try: os.remove(output_filename_02)
except FileNotFoundError: pass
    
parse_access_log_02(input_filename_02, output_filename_02, json_file_02)




#03. Заменяем динамические данные шаблонами: /api/v1/repo/123 -> /api/v1/repo/{repo}
input_filename_03 = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Results/result_02.txt"
output_filename_03_01 = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Results/result_03_01.txt"
output_filename_03_02 = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Results/result_03_02.txt"
json_file_03 = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Configs/parser_03.json"

"""
try: os.remove(output_filename_03_01)
except FileNotFoundError: pass

try: os.remove(output_filename_03_02)
except FileNotFoundError: pass
"""

parse_access_log_03(input_filename_03, output_filename_03_01, output_filename_03_02, json_file_03)


now = datetime.now()
print(f"Success! {now}")