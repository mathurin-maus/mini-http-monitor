import requests
import sys
import time 
import json


def load_json(json_name):
    with open(json_name, encoding="utf-8") as file:
        return(json.load(file))



def check_http(url):

    start = time.perf_counter()

    try:
        status = requests.get(url, timeout=3).status_code
        error = None
    except requests.exceptions.Timeout:
        status = None 
        error = "Timeout" 
    except requests.exceptions.ConnectionError:
        status = None 
        error = "Connection error"  

    end = time.perf_counter()

    return (status, end - start, error)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        has_failure = False
        try:
            services = load_json("services.json")
        except FileNotFoundError:
            print("File not found")
            sys.exit(1)

        for service in services:
            status, duration, error = check_http(service["url"])
            if status is None:
                print(service["name"], "-", error, " - ", duration*1000, " ms")
                has_failure = True 
            else:
                print(service["name"], "-", "HTTP ", status, " - ", duration*1000, " ms")
                if status != 200:
                    has_failure = True      
        if has_failure:
            sys.exit(1)
    else: 
        status, duration, error = check_http(sys.argv[1])
        if status is None:
            print(error, " - ", duration*1000, " ms")    
            sys.exit(1)
        else:
            print("HTTP ", status, " - ", duration*1000, " ms")
            if status != 200:
                sys.exit(1)

