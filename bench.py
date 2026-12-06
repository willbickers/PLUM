import requests
import statistics
from concurrent.futures import ThreadPoolExecutor


url = "http://localhost:11434/api/generate"

data = {
"model": "llama3.1:8b",
"prompt": "Explain rocket science in depth.",
"stream": False  

}

def run_once():
    response = requests.post(url, json=data)
    result = response.json()
    
    token = result["eval_count"]
    seconds = result["eval_duration"] / 1_000_000_000  # Convert nanoseconds to seconds
        
    speed = token / seconds
    return round(speed, 1)

with ThreadPoolExecutor(max_workers=2) as pool:
    speeds = list(pool.map(lambda _: run_once(), range(2)))
    
print(statistics.median(speeds))

