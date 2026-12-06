"""Custom Streamlit component: the password display with its copy button."""

from __future__ import annotations

import streamlit as st

from .strength import Level

_HTML = """
<div class="tray">
  <output class="password"></output>
  <div class="meter" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
  <div class="foot">
    <p class="strength"></p>
    <button type="button"></button>
  </div>
</div>
"""

_CSS = """
.tray { background: var(--st-secondary-background-color); border-radius: 12px; padding: 24px; }
.password {
  display: block; min-height: 1.6em; font-family: var(--st-code-font);
  font-size: 1.75rem; line-height: 1.6; overflow-wrap: anywhere;
  color: var(--st-text-color); user-select: all;
}
.password .digit { color: #1d4ed8; font-weight: 700; }
.password .symbol { color: #b4235a; font-weight: 700; }
.meter { display: grid; grid-template-columns: repeat(5, 1fr); gap: 4px; margin: 16px 0 12px; }
.meter i { height: 8px; border-radius: 2px; background: #cdd5e0; transition: background .2s ease-out; }
.foot { display: flex; flex-wrap: wrap; gap: 12px; align-items: center; justify-content: space-between; }
.strength { margin: 0; font-family: var(--st-font); color: var(--st-text-color); }
button {
  min-height: 44px; padding: 0 20px; border: 0; border-radius: 8px; cursor: pointer;
  background: var(--st-primary-color); color: #fff; font: 600 1rem var(--st-font);
}
button:hover { filter: brightness(1.12); }
button:focus-visible { outline: 3px solid var(--st-text-color); outline-offset: 2px; }
@media (max-width: 480px) { .password { font-size: 1.35rem; } button { width: 100%; } }
@media (prefers-reduced-motion: reduce) { .meter i { transition: none; } }
"""

_JS = """
export default function ({ data, parentElement }) {
  const output = parentElement.querySelector(".password");
  output.setAttribute("aria-label", data.resultLabel);
  output.replaceChildren(...Array.from(data.password, (char) => {
    const span = document.createElement("span");
    span.textContent = char;
    if (/[0-9]/.test(char)) span.className = "digit";
    else if (!/[a-z\\s]/i.test(char)) span.className = "symbol";
    return span;
  }));

  parentElement.querySelectorAll(".meter i").forEach((bar, index) => {
    bar.style.background = index <= data.level ? data.color : "";
  });
  parentElement.querySelector(".strength").textContent = data.strengthText;

  const button = parentElement.querySelector("button");
  button.textContent = data.copy;
  let timer;
  button.onclick = async () => {
    try {
      await navigator.clipboard.writeText(data.password);
      button.textContent = data.copied;
    } catch {
      button.textContent = data.copyFailed;
    }
    clearTimeout(timer);
    timer = setTimeout(() => (button.textContent = data.copy), 2500);
  };
  return () => clearTimeout(timer);
}
"""

_LEVEL_COLORS = {
    Level.VERY_WEAK: "#b91c1c",
    Level.WEAK: "#c2410c",
    Level.FAIR: "#a16207",
    Level.STRONG: "#15803d",
    Level.VERY_STRONG: "#0f6b4f",
}

_component = st.components.v2.component("password_tray", html=_HTML, css=_CSS, js=_JS)


def password_tray(password: str, level: Level, strength_text: str, text: dict) -> None:
    """Show a password, its strength meter and a copy button."""
    _component(
        key="password_tray",
        data={
            "password": password,
            "level": int(level),
            "color": _LEVEL_COLORS[level],
            "strengthText": strength_text,
            "resultLabel": text["result"],
            "copy": text["copy"],
            "copied": text["copied"],
            "copyFailed": text["copy_failed"],
        },
    )
