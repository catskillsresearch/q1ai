from get_performance import get_performance
import pandas as pd

def df_forecasts_and_scores(questions):
    performance = [get_performance(q) for q in questions]
    performance = [x for x in performance if x['my_peer_score'] is not None]
    df = pd.DataFrame(performance)
    df['open'] = pd.to_datetime(df['open'])
    df['close'] = pd.to_datetime(df['close'])
    df['duration'] = df['close'] - df['open']
    df['duration'] = df['duration'].apply(lambda x: x.days)
    df = df.sort_values('my_peer_score').reset_index(drop=True)
    return df