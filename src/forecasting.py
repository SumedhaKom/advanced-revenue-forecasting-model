import pandas as pd
import numpy as np
from statsmodels.tsa.statespace.sarimax import SARIMAX
from data_generation import generate_revenue_data
from visualization import plot_revenue_forecast


def run_forecast():

    # Generate synthetic SaaS revenue
    revenue = generate_revenue_data()

    # Log transform for stability
    log_revenue = np.log(revenue)

    # Stable SARIMA configuration
    model = SARIMAX(
        log_revenue,
        order=(1, 1, 1),
        seasonal_order=(0, 0, 0, 0),
        enforce_stationarity=True,
        enforce_invertibility=True
    )

    results = model.fit(disp=False)

    # Forecast 12 months ahead
    forecast = results.get_forecast(steps=12)
    forecast_df = forecast.summary_frame()

    # Convert back from log scale
    forecast_df["mean"] = np.exp(forecast_df["mean"])
    forecast_df["mean_ci_lower"] = np.exp(forecast_df["mean_ci_lower"])
    forecast_df["mean_ci_upper"] = np.exp(forecast_df["mean_ci_upper"])

    # Strategic scenarios
    optimistic = forecast_df["mean"] * 1.08
    pessimistic = forecast_df["mean"] * 0.94

    # Executive metrics
    baseline_total = forecast_df["mean"].sum()
    optimistic_total = optimistic.sum()
    pessimistic_total = pessimistic.sum()

    print("\n===== 12-Month Revenue Forecast Summary =====\n")

    print(f"Baseline Revenue (12M): ${baseline_total:,.2f}")
    print(f"Optimistic Scenario (+8%): ${optimistic_total:,.2f}")
    print(f"Pessimistic Scenario (-6%): ${pessimistic_total:,.2f}")

    print("\nScenario Impact vs Baseline:")
    print(f"Optimistic: {((optimistic_total/baseline_total - 1)*100):.2f}%")
    print(f"Pessimistic: {((pessimistic_total/baseline_total - 1)*100):.2f}%")

    # Visualization
    plot_revenue_forecast(
        revenue,
        forecast_df,
        optimistic,
        pessimistic
    )


if __name__ == "__main__":
    run_forecast()
