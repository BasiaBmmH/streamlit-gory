# Przykładowa aplikacja Streamlit – góry

Aplikacja wyświetla listę dziesięciu najwyższych szczytów świata, ich wysokości i regiony.
Zawiera wyszukiwarkę oraz filtr minimalnej wysokości.

## Uruchomienie lokalne

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Wdrożenie na Render

Utwórz w Render usługę **Web Service** połączoną z repozytorium GitHub zawierającym te pliki.

- Build Command: `pip install -r requirements.txt`
- Start Command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`

Wybierz plan instancji odpowiedni do swoich potrzeb.
