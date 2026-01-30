import streamlit as st
import matplotlib.pyplot as plt

import preprocessor
import helper

st.set_page_config(page_title="WhatsApp Chat Analyzer", layout="wide")

st.sidebar.title("WhatsApp Chat Analyzer")
uploaded_file = st.sidebar.file_uploader("Upload WhatsApp Chat (.txt)", type=["txt"])

if uploaded_file is not None:
    data = uploaded_file.read().decode("utf-8", errors="ignore")
    df = preprocessor.preprocess(data)

    st.sidebar.markdown(f"**Messages loaded:** {df.shape[0]}")

    if df.empty:
        st.warning("No valid messages found. Check chat format.")
    else:
        user_list = df['user'].unique().tolist()
        if 'group_notification' in user_list:
            user_list.remove('group_notification')

        user_list.sort()
        user_list.insert(0, "Overall")

        selected_user = st.sidebar.selectbox("Show analysis for", user_list)

        if st.sidebar.button("Show Analysis"):

            num_messages, words, media, links = helper.fetch_stats(selected_user, df)

            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Total Messages", num_messages)
            col2.metric("Total Words", words)
            col3.metric("Media Shared", media)
            col4.metric("Links Shared", links)

            st.title("Monthly Timeline")
            timeline = helper.monthly_timeline(selected_user, df)
            if not timeline.empty:
                fig, ax = plt.subplots()
                ax.plot(timeline['month'], timeline['message'])
                plt.xticks(rotation=45)
                st.pyplot(fig)

            st.title("Daily Timeline")
            daily = helper.daily_timeline(selected_user, df)
            if not daily.empty:
                fig, ax = plt.subplots()
                ax.plot(daily['date'], daily['message'])
                plt.xticks(rotation=45)
                st.pyplot(fig)

            st.title("Weekly Activity Heatmap")
            heatmap = helper.activity_heatmap(selected_user, df)
            if not heatmap.empty:
                fig, ax = plt.subplots()
                ax.imshow(heatmap)
                ax.set_xlabel("Hour")
                ax.set_ylabel("Day")
                st.pyplot(fig)

            if selected_user == "Overall":
                st.title("Most Active Users")
                x, percent_df = helper.most_busy_users(df)
                if not x.empty:
                    fig, ax = plt.subplots()
                    ax.bar(x.index, x.values)
                    plt.xticks(rotation=45)
                    st.pyplot(fig)
                    st.dataframe(percent_df)

            st.title("Most Common Words")
            common_words = helper.most_common_words(selected_user, df)
            if not common_words.empty:
                fig, ax = plt.subplots()
                ax.bar(common_words['word'], common_words['count'])
                plt.xticks(rotation=45)
                st.pyplot(fig)
            else:
                st.info("No significant words found.")

            st.title("Emoji Analysis")
            emoji_df = helper.emoji_helper(selected_user, df)
            if not emoji_df.empty:
                st.dataframe(emoji_df)
            else:
                st.info("No emojis found.")
