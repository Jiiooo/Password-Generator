# Password Generator

A bilingual (English / Indonesian) web app that creates strong random passwords, built with Python and Streamlit.

![Password generator in English](docs/screenshots/generator-en.png)

## Features

- Cryptographically secure randomness from Python's [`secrets`](https://docs.python.org/3/library/secrets.html) module
- Lengths from 4 to 100, with uppercase, lowercase, number and symbol toggles
- At least one character of every selected type is guaranteed
- Strengthen mode: append random characters to a password you already have
- Strength meter based on an entropy estimate
- Copy button, and numbers and symbols highlighted for easier reading
- English and Indonesian interface; `?lang=id` and `?mode=strengthen` link directly to a view

| Indonesian | Strengthen mode |
| --- | --- |
| ![Indonesian interface](docs/screenshots/generator-id.png) | ![Strengthening an existing password](docs/screenshots/strengthen-id.png) |

<img src="docs/screenshots/mobile-id.png" alt="Mobile layout" width="260">

## Tech stack

- Python 3.10+
- Streamlit 1.68, including a small custom component (HTML, CSS, JavaScript) for the password display
- pytest, with Streamlit's `AppTest` for interface tests
- Atkinson Hyperlegible Next and Mono, loaded from Google Fonts, so `0`/`O` and `l`/`1` are easy to tell apart

## Run locally

```bash
git clone https://github.com/Jiiooo/Password-Generator.git
cd Password-Generator
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens at <http://localhost:8501>.

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

## Project structure

```
app.py                   Streamlit interface
passwordgen/
  generator.py           password generation (no UI code)
  strength.py            entropy estimate and strength levels
  i18n.py                English and Indonesian text
  components.py          password display with copy button
tests/                   unit and interface tests
.streamlit/config.toml   theme
```

## How strength is estimated

For random characters the estimate is `length × log2(pool size)` bits. In strengthen mode, the part you typed is credited with at most 2 bits per character because people choose predictable text. Levels start at 36 bits (weak), 50 (fair), 70 (strong) and 100 (very strong). It is a guide, not a guarantee: it does not check dictionaries or leaked-password lists.

## Privacy

The app does not store or log passwords. Streamlit runs Python on the server, so generated and typed passwords travel between your browser and that server. For passwords you rely on, run the app locally.

## Deploy to Streamlit Community Cloud

1. Push this repository to your GitHub account.
2. Sign in at <https://share.streamlit.io> with GitHub.
3. Choose **Create app**, then pick the repository and branch.
4. Set the main file path to `app.py` and select **Deploy**.

Dependencies are read from `requirements.txt` and the theme from `.streamlit/config.toml`. The copy button needs HTTPS or localhost; Community Cloud serves HTTPS.

## License

See [LICENSE](LICENSE).
