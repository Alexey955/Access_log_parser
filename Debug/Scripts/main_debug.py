from debug_01_get_matches_for_one_tmpl import get_matches_for_one_tmpl
from parser_03 import parse_access_log_03
from debug_03_get_uniq_req import get_uniq_req
from parser_02 import parse_access_log_02
import os
#from influx_debug_02 import send_to_influx
#from influx_debug_batch_02 import send_to_influx_batch
from influx_debug_batch import send_to_influx_batch
from datetime import datetime

"""
#01. Получаем совпадения для одного шаблона
debug_01_input_filename = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Results/result_03_02.txt"
debug_01_output_filename = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Debug/Results/debug_01.txt"
debug_01_expression = "/privileges"
#[\\w\\-.]+

try: os.remove(debug_01_output_filename)
except FileNotFoundError: pass
    
get_matches_for_one_tmpl(debug_01_input_filename, debug_01_output_filename, debug_01_expression)



#02. Заменяем динамические данные шаблонами: /api/v1/repo/123 -> /api/v1/repo/{repo}
debug_02_input_filename = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Debug/Results/debug_01.txt"
debug_02_output_filename = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Debug/Results/debug_02.txt"
debug_02_json_file_04 = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Debug/Configs/debug_02.json"

try: os.remove(debug_02_output_filename)
except FileNotFoundError: pass
    
parse_access_log_03(debug_02_input_filename, debug_02_output_filename, debug_02_json_file_04)


#03. Получаем список запросов без дубликатов
debug_03_input_filename = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Debug/Results/debug_02.txt"
debug_03_output_filename = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Debug/Results/debug_03.txt"

try: os.remove(debug_03_output_filename)
except FileNotFoundError: pass
    
get_uniq_req(debug_03_input_filename, debug_03_output_filename)


#04. Исключаем лишние запросы
debug_04_input_filename = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Debug/Results/debug_03.txt"
debug_04_output_filename = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Debug/Results/debug_04.txt"
debug_04_json_file = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Debug/Configs/debug_04.json"

try: os.remove(debug_04_output_filename)
except FileNotFoundError: pass
    
parse_access_log_02(debug_04_input_filename, debug_04_output_filename, debug_04_json_file)
"""


#05. Отправляем в InfluxDB
debug_05_input_filename = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Results/result_03_01.txt"
#debug_05_input_filename = "C:/Users/a.vasiliev/VasilevAA/Utils/01. Parser access logs/Debug/Results/debug_influx.txt"
send_to_influx_batch(debug_05_input_filename)


now = datetime.now()
print(f"Success! {now}")