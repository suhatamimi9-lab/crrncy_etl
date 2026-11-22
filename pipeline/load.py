
import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()


def load_data(df):
    print("Starting database loading...")

    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise ValueError("DATABASE_URL is not configured")

    engine = create_engine(database_url, pool_pre_ping=True)

    insert_query = text("""
        INSERT INTO exchange_rates (
            rate_date,
            base_currency,
            target_currency,
            exchange_rate
        )
        VALUES (
            :rate_date,
            :base_currency,
            :target_currency,
            :exchange_rate
        )
        ON CONFLICT (rate_date, base_currency, target_currency)
        DO UPDATE SET
            exchange_rate = EXCLUDED.exchange_rate;
    """)

    records = df.to_dict(orient="records")

    try:
        with engine.begin() as connection:
            connection.execute(insert_query, records)

        print(f"Loaded {len(df)} records successfully!")

    except Exception as e:
        print(f"Error loading data: {e}")
        raise

    finally:
        engine.dispose()
