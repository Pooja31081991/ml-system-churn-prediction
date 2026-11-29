import requests
import time

n_requests = 100

latencies = []

payload = {

    "tenure": 5,

    "MonthlyCharges": 55,

    "TotalCharges": 250,

    "Contract": "Month-to-month",

    "InternetService": "Fiber optic",

    "PaymentMethod":
        "Electronic check"
}

for _ in range(n_requests):

    start = time.time()

    requests.post(
        "http://localhost:8000/predict",
        json=payload
    )

    latency = (
        time.time() - start
    ) * 1000

    latencies.append(latency)

latencies.sort()

print(
    "P50:",
    latencies[50]
)

print(
    "P95:",
    latencies[95]
)

print(
    "P99:",
    latencies[99]
)