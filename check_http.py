import requests
import sys
import time 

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

if len(sys.argv) < 2:
    print("Usage: py check_http.py <url>")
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
