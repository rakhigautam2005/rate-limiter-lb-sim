import requests
import time
import matplotlib.pyplot as plt

BASE_URL = "http://localhost:8000"

ENDPOINTS = {
    "Fixed Window": "/request",
    "Sliding Log": "/request-sliding-log",
    "Sliding Counter": "/request-sliding-counter",
    "Token Bucket": "/request-token-bucket",
}

NUM_REQUESTS = 20

def test_endpoint(name, path):
    accepted = 0
    rejected = 0
    client_id = f"loadtest2_{name.replace(chr(32), chr(95))}"
    session = requests.Session()

    start = time.time()
    for i in range(NUM_REQUESTS):
        try:
            response = session.get(f"{BASE_URL}{path}", params={"client_id": client_id}, timeout=10)
            if response.status_code == 200:
                accepted += 1
            else:
                rejected += 1
        except Exception as e:
            print(f"Error hitting {name}: {e}")
            rejected += 1
    elapsed = time.time() - start

    print(f"  Took {elapsed:.2f} seconds for {NUM_REQUESTS} requests")
    return accepted, rejected

def main():
    results = {}

    for name, path in ENDPOINTS.items():
        print(f"Testing {name}...")
        accepted, rejected = test_endpoint(name, path)
        results[name] = (accepted, rejected)
        print(f"  Accepted: {accepted}, Rejected: {rejected}")

    names = list(results.keys())
    accepted_counts = [results[n][0] for n in names]
    rejected_counts = [results[n][1] for n in names]

    x = range(len(names))
    plt.figure(figsize=(10, 6))
    plt.bar(x, accepted_counts, label="Accepted", color="green")
    plt.bar(x, rejected_counts, bottom=accepted_counts, label="Rejected", color="red")
    plt.xticks(list(x), names)
    plt.ylabel(f"Requests (out of {NUM_REQUESTS})")
    plt.title("Rate Limiter Comparison: Accepted vs Rejected under burst load")
    plt.legend()
    plt.tight_layout()
    plt.savefig("comparison_results.png")
    print("\nSaved graph to comparison_results.png")
    plt.show()

if __name__ == "__main__":
    main()
