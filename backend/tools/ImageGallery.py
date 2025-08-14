
# tools/ImageGallery.py
import streamlit as st
from pathlib import Path

def show_generated_covers(title: str):
    folder = Path("generated_covers")
    pattern = f"{title.replace(' ', '_')}"
    covers = [img for img in folder.glob(f"{pattern}*.png")]
    for img in covers:
        st.image(str(img), caption=f"Coperta pentru: {title}", use_column_width=True)
