"""Streamlit interface for the password generator. Run: streamlit run app.py"""

from __future__ import annotations

import streamlit as st

from passwordgen.components import password_tray
from passwordgen.generator import (
    MAX_LENGTH,
    MIN_LENGTH,
    CharClass,
    generate_password,
    strengthen_password,
)
from passwordgen.i18n import LANGUAGES, TEXT
from passwordgen.strength import human_bits, level_for, random_bits

MODES = ("new", "strengthen")
DEFAULT_LENGTH = {"new": 16, "strengthen": 8}


def choose_language() -> str:
    """Language switch; ``?lang=id`` preselects Indonesian."""
    requested = st.query_params.get("lang", "en")
    default = requested if requested in LANGUAGES else "en"
    current = st.session_state.get("lang") or default
    language = st.segmented_control(
        TEXT[current]["language"],
        list(LANGUAGES),
        default=default,
        format_func=LANGUAGES.get,
        key="lang",
        required=True,
        label_visibility="collapsed",
    )
    st.query_params["lang"] = language
    return language


def choose_classes(text: dict) -> list[CharClass]:
    st.markdown(f"**{text['include']}**")
    columns = st.columns(2)
    return [
        char_class
        for index, char_class in enumerate(CharClass)
        if columns[index % 2].checkbox(
            text["classes"][char_class], value=True, key=f"class_{char_class.name}"
        )
    ]


def current_result(mode: str, existing: str, length: int, classes: list[CharClass]) -> str:
    """Keep the same password across reruns until a setting changes."""
    settings = (mode, existing, length, tuple(classes))
    if st.session_state.get("settings") != settings:
        st.session_state.settings = settings
        st.session_state.password = (
            generate_password(length, classes)
            if mode == "new"
            else strengthen_password(existing, length, classes)
        )
    return st.session_state.password


def forget_result() -> None:
    st.session_state.pop("settings", None)


def main() -> None:
    st.set_page_config(page_title="Password Generator", page_icon=":material/key:")

    # Less top padding so the whole tool fits a 1440x900 window.
    st.html("<style>.stMainBlockContainer { padding-top: 2.5rem; padding-bottom: 2rem; }</style>")

    language = choose_language()
    text = TEXT[language]
    st.title(text["title"], anchor=False)
    st.markdown(text["intro"])

    # Filled last, but shown above the settings.
    result_area = st.container()

    requested = st.query_params.get("mode", "new")
    # Keys do not depend on the language, so switching it keeps every setting.
    mode = st.radio(
        text["mode"],
        MODES,
        index=MODES.index(requested) if requested in MODES else 0,
        format_func=lambda value: text[f"mode_{value}"],
        horizontal=True,
        key="mode",
    )

    existing = ""
    if mode == "strengthen":
        existing = st.text_input(
            text["existing"], type="password", key="existing", max_chars=128
        )
        st.markdown(f":small[{text['existing_help']}]")

    length = st.slider(
        text["length" if mode == "new" else "extra_length"],
        MIN_LENGTH,
        MAX_LENGTH,
        DEFAULT_LENGTH[mode],
        key=f"length_{mode}",
    )
    classes = choose_classes(text)

    with result_area:
        if not classes:
            forget_result()
            st.error(text["no_class"], icon=":material/error:")
        elif mode == "strengthen" and not existing:
            forget_result()
            st.info(text["need_existing"], icon=":material/edit:")
        else:
            password = current_result(mode, existing, length, classes)
            bits = random_bits(length, classes)
            if mode == "strengthen":
                bits += human_bits(existing)
            level = level_for(bits)
            strength_text = (
                f"{text['strength']}: {text['levels'][level]} "
                f"({text['bits'].format(bits=int(bits))})"
            )
            password_tray(password, level, strength_text, text)
            st.button(
                text["regenerate"], icon=":material/refresh:", on_click=forget_result
            )


main()
