import streamlit as st
import json
import os

DATA_PATH = "data/books.json"

st.set_page_config(page_title="Book Search App", layout="wide")
st.title("📚 Book Search (Scraped via Scrapy)")

# Load data
if os.path.exists(DATA_PATH):
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
else:
    st.warning("Data belum tersedia. Pastikan file books.json ada di folder data.")
    st.stop()

# Input pencarian
query = st.text_input("Cari judul buku:", "")

# Filter data
if query:
    filtered = [item for item in data if query.lower() in item["title"].lower()]
    st.markdown(f"### Ditemukan {len(filtered)} hasil")
else:
    filtered = data
    st.markdown(f"### Ditemukan {len(filtered)} hasil")

# Tampilkan hasil
for item in filtered:
    # Menggabungkan domain utama dengan link yang ada di json
    full_link = f"http://books.toscrape.com/{item['link']}"
    
    st.markdown(f"**[{item['title']}]({full_link})**")
    st.markdown(f"Price: {item['price']} | Rating: {item['rating']} | Availability: {item['availability']}")
    st.markdown("---")