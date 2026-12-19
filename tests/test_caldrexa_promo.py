from __future__ import annotations

import os
import py_compile

from core.config import _MEM_CACHE, AutoGISConfig

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def test_caldrexa_promo_shown_flag_defaults_false_and_persists():
    _MEM_CACHE.pop("caldrexa_promo_shown", None)
    cfg = AutoGISConfig()
    assert cfg.caldrexa_promo_shown is False

    cfg.caldrexa_promo_shown = True
    assert cfg.caldrexa_promo_shown is True


def test_studio_stylesheet_contains_footer_rule():
    with open(os.path.join(_REPO_ROOT, "ui", "theme.py"), "r", encoding="utf-8") as fh:
        theme_src = fh.read()
    assert "QFrame#AutoGISFooter" in theme_src


def test_caldrexa_constants_and_syntax():
    targets = [
        os.path.join(_REPO_ROOT, "plugin.py"),
        os.path.join(_REPO_ROOT, "core", "config.py"),
        os.path.join(_REPO_ROOT, "ui", "theme.py"),
        os.path.join(_REPO_ROOT, "ui", "widgets.py"),
        os.path.join(_REPO_ROOT, "ui", "dock_panel.py"),
    ]
    for path in targets:
        py_compile.compile(path, doraise=True)

    with open(os.path.join(_REPO_ROOT, "ui", "widgets.py"), "r", encoding="utf-8") as fh:
        widgets_src = fh.read()
    assert "https://caldrexa.vercel.app/" in widgets_src
    assert "Want automated 24×7 satellite pipelines & live web observatories?" in widgets_src
    assert "Try Caldrexa Studio (Free Desktop App)" in widgets_src
    assert "class CaldrexaFooterBar" in widgets_src
    assert "class CaldrexaPromoPopup" in widgets_src
    assert 'QPushButton("×"' in widgets_src

    with open(os.path.join(_REPO_ROOT, "ui", "dock_panel.py"), "r", encoding="utf-8") as fh:
        dock_src = fh.read()
    assert "CaldrexaFooterBar(self)" in dock_src

    with open(os.path.join(_REPO_ROOT, "plugin.py"), "r", encoding="utf-8") as fh:
        plugin_src = fh.read()
    assert "_maybe_show_caldrexa_popup" in plugin_src
    assert "caldrexa_promo_shown" in plugin_src
