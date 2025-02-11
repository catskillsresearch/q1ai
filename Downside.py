import pandas as pd
import numpy as np

def Downside(df, benchmark, window_days):
    """
    Calculate the rolling downside capture ratio for unevenly spaced data.

    Parameters:
    df (pd.DataFrame): DataFrame of fund prices with a 'Close' column indexed by date
    benchmark (pd.DataFrame): DataFrame of benchmark prices with a 'Close' column indexed by date
    window_days (int): Window size in calendar days

    Returns:
    pd.DataFrame: DataFrame containing the rolling downside capture ratios
    """
    # Ensure both DataFrames are sorted by index
    df = df.sort_index()
    benchmark = benchmark.sort_index()

    # Create a result DataFrame with the same index as the input DataFrame
    result = pd.DataFrame(index=df.index, columns=['Downside_Capture_Ratio'])

    # Iterate through the DataFrame
    for end_date in df.index:
        # Calculate the start date for the rolling window
        start_date = end_date - pd.Timedelta(days=window_days)

        # Filter data within the window
        window_fund = df.loc[start_date:end_date, 'Close']
        window_benchmark = benchmark.loc[start_date:end_date, 'Close']

        # Calculate returns for fund and benchmark
        fund_returns = window_fund.pct_change().dropna()
        benchmark_returns = window_benchmark.pct_change().dropna()

        # Filter only negative benchmark returns (downside periods)
        downside_benchmark_returns = benchmark_returns[benchmark_returns < 0]
        downside_fund_returns = fund_returns[benchmark_returns < 0]

        # Calculate downside capture ratio
        if len(downside_benchmark_returns) > 0:
            # Prevent negative ratios by taking absolute values
            downside_capture = abs(np.mean(downside_fund_returns) / np.mean(downside_benchmark_returns))
            result.loc[end_date, 'Downside_Capture_Ratio'] = max(0, downside_capture)
        else:
            result.loc[end_date, 'Downside_Capture_Ratio'] = 0

    return result.Downside_Capture_Ratio.astype(np.float64)