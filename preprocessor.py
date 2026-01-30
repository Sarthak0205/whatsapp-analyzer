import re
import pandas as pd

def preprocess(data):
    # BULLETPROOF WhatsApp date-time pattern
    pattern = r'\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}(?:\s?[apAP][mM])?\s-\s'

    # Split messages and extract dates
    messages = re.split(pattern, data)[1:]
    dates = re.findall(pattern, data)

    # Safety check
    if len(messages) == 0 or len(dates) == 0:
        return pd.DataFrame(columns=['date', 'user', 'message'])

    df = pd.DataFrame({
        'user_message': messages,
        'message_date': dates
    })

    # Clean date column
    df['message_date'] = df['message_date'].astype(str).str.replace(' - ', '', regex=False)

    # Flexible datetime parsing
    df['date'] = pd.to_datetime(df['message_date'], errors='coerce')

    # Drop rows where date could not be parsed
    df = df.dropna(subset=['date'])

    df.drop(columns=['message_date'], inplace=True)

    # Separate user and message
    users = []
    messages_cleaned = []

    for message in df['user_message']:
        entry = re.split(r'([\w\W]+?):\s', message, maxsplit=1)
        if len(entry) > 2:
            users.append(entry[1])
            messages_cleaned.append(entry[2])
        else:
            users.append('group_notification')
            messages_cleaned.append(entry[0])

    df['user'] = users
    df['message'] = messages_cleaned
    df.drop(columns=['user_message'], inplace=True)

    # Time features
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month_name()
    df['day'] = df['date'].dt.day
    df['hour'] = df['date'].dt.hour
    df['day_name'] = df['date'].dt.day_name()

    return df
