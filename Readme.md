# WhatsApp Chat Analyzer 📊

A Streamlit-based web application to analyze exported WhatsApp chat data and extract meaningful insights such as message statistics, activity timelines, most active users, common words, and emoji usage.

## Features
- User-wise and overall chat analysis
- Message, word, media, and link statistics
- Monthly & daily activity timelines
- Weekly activity heatmap
- Most active users analysis
- Common words & emoji analysis
- Hinglish stopword handling

## Tech Stack
- Python
- Streamlit
- Pandas
- Matplotlib

## How to Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py


## Input

Upload a .txt file exported from WhatsApp (without media).

## Note

The app is designed to handle common WhatsApp export formats (12/24-hour, am/pm variations).