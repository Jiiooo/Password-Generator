from pathlib import Path

from streamlit.testing.v1 import AppTest

from passwordgen.i18n import TEXT

APP = str(Path(__file__).resolve().parents[1] / "app.py")


def run_app(**query):
    app = AppTest.from_file(APP, default_timeout=30)
    for key, value in query.items():
        app.query_params[key] = value
    return app.run()


def test_generates_on_load():
    app = run_app()
    assert not app.exception
    assert len(app.session_state.password) == 16


def test_password_survives_language_switch():
    app = run_app()
    before = app.session_state.password
    app.session_state.lang = "id"
    app.run()
    assert app.title[0].value == TEXT["id"]["title"]
    assert app.session_state.password == before


def test_regenerate_gives_new_password():
    app = run_app()
    before = app.session_state.password
    app.button[0].click().run()
    assert app.session_state.password != before


def test_error_when_no_class_selected():
    app = run_app()
    for box in app.checkbox:
        box.uncheck()
    app.run()
    assert app.error[0].value == TEXT["en"]["no_class"]
    assert not app.button


def test_strengthen_mode():
    app = run_app(mode="strengthen", lang="id")
    assert app.info[0].value == TEXT["id"]["need_existing"]
    app.text_input[0].input("kucing").run()
    assert app.session_state.password.startswith("kucing")
    assert len(app.session_state.password) == 14


def test_translations_have_the_same_keys():
    assert TEXT["en"].keys() == TEXT["id"].keys()
