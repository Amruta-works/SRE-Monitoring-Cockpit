print("SRE Monitoring Cockpit")
import requests
import time
def check_website(url):
    start_time = time.time()
    try:
        response = requests.get(url, timeout=5)
        end_time = time.time()
        response_time = (end_time - start_time) * 1000
        return {
            "url": url,
            "status_code": response.status_code,
            "response_time_ms": round(response_time, 2),
            "is_available": response.ok
        }
    except requests.RequestException:
        return {
            "url": url,
            "status_code": None,
            "response_time_ms": None,
            "is_available": False
        }
result = check_website("https://www.google.com")
print(result)
