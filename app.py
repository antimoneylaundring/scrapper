import streamlit as st
import pandas as pd

st.set_page_config(page_title="Ads & Telegram Scraper")

st.title("📊 Keyword Scraper Tool")

keyword = st.text_input("Enter keyword")

platforms = st.multiselect(
    "Select platform",
    ["Facebook Ads Library", "Telegram"]
)

start = st.button("Start Scraping")

if start and keyword and platforms:
    st.info("Scraping started...")

    data = []

    if "Telegram" in platforms:
        # telegram_scrape(keyword)
        data.append({
            "platform": "Telegram",
            "keyword": keyword,
            "text": "Sample telegram message",
            "link": "https://t.me/sample"
        })

    if "Facebook Ads Library" in platforms:
        # fb_ads_scrape(keyword)
        data.append({
            "platform": "Facebook",
            "keyword": keyword,
            "text": "Sample facebook ad",
            "link": "https://facebook.com/ad"
        })

    df = pd.DataFrame(data)

    st.success("Scraping completed")
    st.dataframe(df)

    st.download_button(
        "Download Excel",
        df.to_excel(index=False),
        "scraped_data.xlsx"
    )