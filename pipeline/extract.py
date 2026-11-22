import requests
def extract_data():
    print("Starting extraction...")
    url = "https://api.frankfurter.dev/v1/latest?base=USD"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    data = response.json()
    print("Extraction completed!")
    return data
