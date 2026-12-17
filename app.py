import streamlit as st

st.set_page_config(
    page_title="Najwyższe góry świata",
    page_icon="🏔️",
    layout="centered",
)

st.title("🏔️ Najwyższe góry świata")
st.write("Przykładowa aplikacja Streamlit prezentująca wybrane szczyty i ich wysokości.")

mountains = [
    {"Szczyt": "Mount Everest", "Pasmo / region": "Himalaje", "Wysokość (m n.p.m.)": 8849},
    {"Szczyt": "K2", "Pasmo / region": "Karakorum", "Wysokość (m n.p.m.)": 8611},
    {"Szczyt": "Kanczendzonga", "Pasmo / region": "Himalaje", "Wysokość (m n.p.m.)": 8586},
    {"Szczyt": "Lhotse", "Pasmo / region": "Himalaje", "Wysokość (m n.p.m.)": 8516},
    {"Szczyt": "Makalu", "Pasmo / region": "Himalaje", "Wysokość (m n.p.m.)": 8485},
    {"Szczyt": "Cho Oju", "Pasmo / region": "Himalaje", "Wysokość (m n.p.m.)": 8188},
    {"Szczyt": "Dhaulagiri I", "Pasmo / region": "Himalaje", "Wysokość (m n.p.m.)": 8167},
    {"Szczyt": "Manaslu", "Pasmo / region": "Himalaje", "Wysokość (m n.p.m.)": 8163},
    {"Szczyt": "Nanga Parbat", "Pasmo / region": "Himalaje", "Wysokość (m n.p.m.)": 8126},
    {"Szczyt": "Annapurna I", "Pasmo / region": "Himalaje", "Wysokość (m n.p.m.)": 8091},
]

st.subheader("Lista szczytów")

search = st.text_input("Wyszukaj szczyt", placeholder="Np. Everest")
min_height = st.slider("Minimalna wysokość (m n.p.m.)", 0, 9000, 8000, 100)

filtered = [
    mountain for mountain in mountains
    if search.lower() in mountain["Szczyt"].lower()
    and mountain["Wysokość (m n.p.m.)"] >= min_height
]

st.dataframe(
    filtered,
    use_container_width=True,
    hide_index=True,
)

if filtered:
    highest = max(filtered, key=lambda mountain: mountain["Wysokość (m n.p.m.)"])
    st.metric("Najwyższy z wyświetlonych szczytów", highest["Szczyt"],
              f'{highest["Wysokość (m n.p.m.)"]} m n.p.m.')
else:
    st.info("Nie znaleziono szczytów spełniających wybrane kryteria.")

st.caption("Dane mają charakter demonstracyjny. Wysokości podano w metrach nad poziomem morza.")
