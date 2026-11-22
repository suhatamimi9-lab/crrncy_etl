import pandas as pd
def transform_data(data):
    print("Starting transformation...")
    date = data["date"]
    base = data["base"]
    rates = data["rates"]
    records = []
    for currency, rate in rates.items():
        records.append({"rate_date": date, "base_currency": base,"target_currency": currency, "exchange_rate": rate})

    df = pd.DataFrame(records)
    df["rate_date"] = pd.to_datetime(df["rate_date"]).dt.date
    df = df.dropna()
    print("Transformation completed!")
    return df