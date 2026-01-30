from collections import Counter
import pandas as pd
import re
import emoji

def fetch_stats(selected_user, df):
    if df.empty:
        return 0, 0, 0, 0

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    num_messages = df.shape[0]

    words = []
    for message in df['message']:
        words.extend(message.split())

    num_media_messages = df[df['message'] == '<Media omitted>'].shape[0]

    url_pattern = r'https?://\S+|www\.\S+'
    links = re.findall(url_pattern, " ".join(df['message']))

    return num_messages, len(words), num_media_messages, len(links)


def most_busy_users(df):
    if df.empty:
        return pd.Series(dtype=int), pd.DataFrame(columns=['name', 'percent'])

    counts = df['user'].value_counts()
    percent_df = round((counts / counts.sum()) * 100, 2).reset_index()
    percent_df.columns = ['name', 'percent']

    return counts.head(), percent_df


def most_common_words(selected_user, df):
    if df.empty:
        return pd.DataFrame(columns=['word', 'count'])

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    df = df[df['user'] != 'group_notification']

    try:
        with open('stop_hinglish.txt', 'r', encoding='utf-8') as f:
            stop_words = set(f.read().split())
    except:
        stop_words = set()

    words = []

    for message in df['message']:
        for word in message.lower().split():
            word = re.sub(r'[^\w]', '', word)
            if word and word not in stop_words:
                words.append(word)

    counter = Counter(words).most_common(20)

    if not counter:
        return pd.DataFrame(columns=['word', 'count'])

    return pd.DataFrame(counter, columns=['word', 'count'])


def emoji_helper(selected_user, df):
    if df.empty:
        return pd.DataFrame(columns=['emoji', 'count'])

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    emojis = []

    for message in df['message']:
        for char in message:
            if char in emoji.EMOJI_DATA:
                emojis.append(char)

    counter = Counter(emojis).most_common()

    if not counter:
        return pd.DataFrame(columns=['emoji', 'count'])

    return pd.DataFrame(counter, columns=['emoji', 'count'])


def monthly_timeline(selected_user, df):
    if df.empty:
        return pd.DataFrame(columns=['year', 'month', 'message'])

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    return df.groupby(['year', 'month']).count()['message'].reset_index()


def daily_timeline(selected_user, df):
    if df.empty:
        return pd.DataFrame(columns=['date', 'message'])

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    return df.groupby('date').count()['message'].reset_index()


def activity_heatmap(selected_user, df):
    if df.empty:
        return pd.DataFrame()

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    return df.pivot_table(
        index='day_name',
        columns='hour',
        values='message',
        aggfunc='count'
    ).fillna(0)
