import re

def get_uniq_req(input_filename, output_filename):
    log_pattern = re.compile(r'(\d{2}:\d{2}:\d{2}.\d{6} \d{2}.\d{2}.\d{4})\t(.*?\t.*?)\t(.*?)$')
    
    lines_seen = set()

    with open(input_filename, 'r', encoding='utf-8') as file_01, \
         open(output_filename, 'w', encoding='utf-8') as file_02:
        for line in file_01:
            match_01 = log_pattern.search(line)
            
            if match_01:
                time_str, method_request, status = match_01.groups()
                
                if method_request not in lines_seen:
                    file_02.write(f"{time_str}\t{method_request}\t{status}\n")
                    lines_seen.add(method_request)
                
if __name__ == "__main__":
    get_uniq_req(input_filename, output_filename) # type: ignore
