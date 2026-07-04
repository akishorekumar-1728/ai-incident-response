import requests


PROM_URL = "http://localhost:9090/api/v1/query"


def query(metric):

    response = requests.get(
        PROM_URL,
        params={"query": metric}
    )

    return response.json()


if __name__ == "__main__":

    data = query("process_resident_memory_bytes")

    print(data)