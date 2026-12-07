<a id="top"></a>

<div align="center">

# 🔐 Password Generator

**Strong random passwords in your browser, in English and Indonesian, powered by Python's `secrets` module.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.68-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Tested with pytest](https://img.shields.io/badge/tested%20with-pytest-0A9EDC?logo=pytest&logoColor=white)](https://docs.pytest.org/)
[![License: MIT](https://img.shields.io/github/license/Jiiooo/Password-Generator)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/Jiiooo/Password-Generator)](https://github.com/Jiiooo/Password-Generator/commits/main)

[**▶ Demo**](#-demo) · [**🖼 Screenshots**](#-screenshots) · [**🚀 Getting started**](#-getting-started) · [**🐞 Report a bug**](https://github.com/Jiiooo/Password-Generator/issues/new)

[![Deploy to Streamlit Community Cloud](https://img.shields.io/badge/Deploy%20to-Streamlit%20Community%20Cloud-FF4B4B?logo=streamlit&logoColor=white)](https://share.streamlit.io/deploy?repository=Jiiooo/Password-Generator&branch=main&mainModule=app.py)

<img src="docs/demo.gif" alt="Animated demo: generating passwords, changing the length, toggling symbols and strengthening an existing password" width="720">

</div>

## 📑 Table of contents

- [Demo](#-demo)
- [Screenshots](#-screenshots)
- [Features](#-features)
- [How it works](#-how-it-works)
- [Tech stack](#-tech-stack)
- [Getting started](#-getting-started)
- [Project structure](#-project-structure)
- [Security and privacy](#-security-and-privacy)
- [Roadmap and known limitations](#-roadmap-and-known-limitations)
- [FAQ and troubleshooting](#-faq-and-troubleshooting)
- [Credits and license](#-credits-and-license)

## ▶ Demo

The animation above is recorded from the real app: it generates a few passwords, drags the length slider, turns symbols off and on, then switches to **Strengthen mine** and appends random characters to a typed password.

There is no hosted instance yet. Run it locally in under a minute ([Getting started](#-getting-started)) or deploy your own copy with the button at the top.

<sub>[↑ back to top](#top)</sub>

## 🖼 Screenshots

| English | Indonesian | Strengthen mode |
| --- | --- | --- |
| ![Password generator in English](docs/screenshots/generator-en.png) | ![Indonesian interface](docs/screenshots/generator-id.png) | ![Strengthening an existing password](docs/screenshots/strengthen-id.png) |

<img src="docs/screenshots/mobile-id.png" alt="Mobile layout" width="260">

<sub>[↑ back to top](#top)</sub>

## ✨ Features

<details open>
<summary><b>🎲 Generation</b></summary>

- 🔒 Cryptographically secure randomness from [`secrets`](https://docs.python.org/3/library/secrets.html) (`secrets.choice` and `secrets.SystemRandom().shuffle`)
- 📏 Lengths from 4 to 100
- 🔤 Toggle uppercase, lowercase, numbers and symbols
- ✅ At least one character of every selected type is guaranteed
- 🔁 Strengthen mode: append random characters to a password you already have

</details>

<details open>
<summary><b>📊 Feedback</b></summary>

- 📶 Five-segment strength meter based on an entropy estimate
- 🎨 Numbers and symbols are colored so the password is easier to read
- 📋 One-click copy button
- 🔠 Atkinson Hyperlegible fonts keep look-alike characters (`0`/`O`, `l`/`1`) apart

</details>

<details>
<summary><b>🌍 Interface</b></summary>

- 🇬🇧 🇮🇩 English and Indonesian
- 🔗 Deep links: `?lang=id` and `?mode=strengthen` open a specific view
- 📱 Responsive layout that also works on phones

</details>

<sub>[↑ back to top](#top)</sub>

## 🧠 How it works

```mermaid
flowchart TD
    A([Open app]) --> B[Choose mode, length and character types]
    B --> C{Any character type selected?}
    C -- No --> E1[Show error]
    C -- Yes --> D{Mode}
    D -- New password --> G["generate_password(length, classes)"]
    D -- Strengthen mine --> F{Existing password typed?}
    F -- No --> E2[Ask for one]
    F -- Yes --> H["existing + generate_password(extra_length, classes)"]
    G --> I["One secrets.choice per selected type, rest from the combined pool, then shuffle"]
    H --> I
    I --> J["Estimate bits: length x log2(pool), plus up to 2 bits per typed character in strengthen mode"]
    J --> K[Show password, strength meter and copy button]
    K -- Setting changes or Generate another --> B
```

**Strength levels** use these lower bounds: 36 bits (weak), 50 (fair), 70 (strong), 100 (very strong). For random characters the estimate is `length × log2(pool size)`. In strengthen mode the part you typed is credited with at most 2 bits per character (and repeated characters count for less), because people choose predictable text. It is a guide, not a guarantee: it does not check dictionaries or leaked-password lists.

The same password is kept across Streamlit reruns until a setting changes or you press **Generate another**.

<sub>[↑ back to top](#top)</sub>

## 🧰 Tech stack

| Area | Technology |
| --- | --- |
| Language | ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) 3.10+ |
| UI | ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white) 1.68, plus a small custom component in HTML, CSS and JavaScript for the password display |
| Randomness | ![Python](https://img.shields.io/badge/secrets-3776AB?logo=python&logoColor=white) standard library module |
| Tests | ![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white) with Streamlit's `AppTest` for interface tests |
| Fonts | ![Google Fonts](https://img.shields.io/badge/Google%20Fonts-4285F4?logo=googlefonts&logoColor=white) Atkinson Hyperlegible Next and Mono |

<sub>[↑ back to top](#top)</sub>

## 🚀 Getting started

**Prerequisites:** Python 3.10 or newer and `git`.

```bash
git clone https://github.com/Jiiooo/Password-Generator.git
cd Password-Generator
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens at <http://localhost:8501>.

<details>
<summary><b>🧪 Run the tests</b></summary>

```bash
pip install -r requirements-dev.txt
pytest
```

</details>

<details>
<summary><b>☁️ Deploy to Streamlit Community Cloud</b></summary>

1. Push this repository (or your fork) to your GitHub account.
2. Sign in at <https://share.streamlit.io> with GitHub.
3. Choose **Create app**, then pick the repository and branch, or use the deploy button at the top of this page.
4. Set the main file path to `app.py` and select **Deploy**.

Dependencies are read from `requirements.txt` and the theme from `.streamlit/config.toml`. The copy button needs HTTPS or localhost; Community Cloud serves HTTPS.

</details>

<details>
<summary><b>⚙️ Configuration</b></summary>

There are no environment variables or secrets. What you can change:

| Name | Where | Purpose |
| --- | --- | --- |
| `lang` | URL query parameter | `en` or `id`; preselects the language |
| `mode` | URL query parameter | `new` or `strengthen`; preselects the mode |
| `[theme]` | `.streamlit/config.toml` | Colors, radius and fonts |
| `[client] toolbarMode` | `.streamlit/config.toml` | Set to `minimal` |
| `[browser] gatherUsageStats` | `.streamlit/config.toml` | Set to `false` |
| `MIN_LENGTH`, `MAX_LENGTH` | `passwordgen/generator.py` | Length limits (4 and 100) |

</details>

<sub>[↑ back to top](#top)</sub>

## 🗂 Project structure

<details>
<summary><b>Show the tree</b></summary>

```
app.py                   Streamlit interface
passwordgen/
  generator.py           password generation (no UI code)
  strength.py            entropy estimate and strength levels
  i18n.py                English and Indonesian text
  components.py          password display with copy button
tests/                   unit and interface tests
docs/                    demo GIF and screenshots
.streamlit/config.toml   theme
```

</details>

<sub>[↑ back to top](#top)</sub>

## 🛡 Security and privacy

> [!NOTE]
> The app does not store or log passwords.

> [!WARNING]
> Streamlit runs Python on the server, so generated and typed passwords travel between your browser and that server. For passwords you rely on, run the app locally, and do not type a password you still use into a public deployment.

> [!TIP]
> The copy button needs HTTPS or `localhost`, a browser requirement for clipboard access.

<sub>[↑ back to top](#top)</sub>

## 🗺 Roadmap and known limitations

- [x] Secure generation with `secrets`
- [x] Strengthen mode for existing passwords
- [x] English and Indonesian interface with deep links
- [x] Unit and interface tests
- [ ] No dictionary or leaked-password check; the strength meter is only an entropy estimate
- [ ] No hosted demo yet (use the deploy button or run it locally)
- [ ] Only two languages (strings live in `passwordgen/i18n.py`)

<sub>[↑ back to top](#top)</sub>

## ❓ FAQ and troubleshooting

<details>
<summary><b>Is it safe to use the generated passwords?</b></summary>

Generation uses `secrets`, which is designed for security-sensitive randomness. Run the app locally for the best privacy; see [Security and privacy](#-security-and-privacy).

</details>

<details>
<summary><b>The copy button does nothing.</b></summary>

Browsers only allow clipboard access on HTTPS or `localhost`. Open the app through one of those, or select the password text and copy it manually.

</details>

<details>
<summary><b>I get an error when no character type is selected.</b></summary>

At least one of uppercase, lowercase, numbers or symbols must be on. Re-enable one and a password appears again.

</details>

<details>
<summary><b><code>streamlit: command not found</code></b></summary>

Activate the virtual environment first (`source .venv/bin/activate`) and run `pip install -r requirements.txt`, or start it with `python -m streamlit run app.py`.

</details>

<details>
<summary><b>The port is already in use.</b></summary>

Run `streamlit run app.py --server.port 8502` to pick another port.

</details>

<sub>[↑ back to top](#top)</sub>

## 🙏 Credits and license

- Built with [Streamlit](https://streamlit.io/) and Python's standard library.
- Fonts: [Atkinson Hyperlegible Next and Mono](https://fonts.google.com/specimen/Atkinson+Hyperlegible+Next), loaded from Google Fonts.
- Released under the [MIT License](LICENSE).

<sub>[↑ back to top](#top)</sub>
