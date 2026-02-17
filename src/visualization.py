import matplotlib.pyplot as plt


def plot_revenue_forecast(
    historical,
    forecast_df,
    optimistic,
    pessimistic
):
    """
    Plots historical revenue, forecast, confidence interval,
    and strategic scenarios.
    """

    plt.figure(figsize=(12, 6))

    # Historical revenue
    plt.plot(
        historical.index,
        historical.values,
        label="Historical Revenue"
    )

    # Baseline forecast
    plt.plot(
        forecast_df.index,
        forecast_df["mean"],
        label="Baseline Forecast"
    )

    # Confidence interval
    plt.fill_between(
        forecast_df.index,
        forecast_df["mean_ci_lower"],
        forecast_df["mean_ci_upper"],
        alpha=0.2,
        label="Confidence Interval"
    )

    # Optimistic scenario
    plt.plot(
        forecast_df.index,
        optimistic,
        linestyle="--",
        label="Optimistic Scenario"
    )

    # Pessimistic scenario
    plt.plot(
        forecast_df.index,
        pessimistic,
        linestyle="--",
        label="Pessimistic Scenario"
    )

    plt.title("Advanced Revenue Forecast with Strategic Scenarios")
    plt.xlabel("Date")
    plt.ylabel("Revenue")
    plt.legend()
    plt.tight_layout()
    plt.show()
