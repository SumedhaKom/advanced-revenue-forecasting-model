def apply_scenario(forecast_df, growth_adjustment=0.0):
    scenario = forecast_df.copy()

    scenario["Adjusted_Revenue"] = (
        scenario["mean"] * (1 + growth_adjustment)
    )

    total_revenue = scenario["Adjusted_Revenue"].sum()

    return scenario[["Adjusted_Revenue"]], total_revenue
