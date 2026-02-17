import pandas as pd
import numpy as np


def generate_revenue_data(months=60):
    np.random.seed(42)

    dates = pd.date_range(start="2019-01-01", periods=months, freq="ME")

    base_growth = 0.02
    revenue = [100000]

    for i in range(1, months):
        shock = np.random.normal(0, 0.01)
        new_revenue = revenue[-1] * (1 + base_growth + shock)
        revenue.append(new_revenue)

    df = pd.DataFrame({
        "Date": dates,
        "Revenue": revenue
    })

    df.set_index("Date", inplace=True)
    return df
