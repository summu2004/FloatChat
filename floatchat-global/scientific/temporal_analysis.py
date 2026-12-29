import pandas as pd

def monthly_summary(frame, time_column='timestamp', value_column='value'):
    """Unweighted observation summaries; not area-weighted ocean climatology."""
    data = pd.DataFrame({'timestamp':pd.to_datetime(frame[time_column],utc=True,errors='coerce'), 'value':pd.to_numeric(frame[value_column],errors='coerce')})
    data = data.dropna().set_index('timestamp')
    return data['value'].resample('MS').agg(['count','mean','median','std']).reset_index()
