#!/usr/bin/env python3
"""Phone build: hide the donation/support UI and drop bundled QR images.

Runs in CI after all checks and before the Go core is built, so the
embedded frontend ships without any donation QR content.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "core" / "cmd" / "hongguotv" / "ui"

HIDE_CSS = """

/* phone build: donation QR content removed */
.side-item[data-page="support"],
#support-page,
.support-page,
#support-modal,
.support-modal,
.diagnostic-support,
#player-diagnostics-support,
.support-methods,
.support-heading,
.support-card,
.support-qr-frame,
.support-thanks,
[data-focus*="support"] {
  display: none !important;
}
"""


def main() -> None:
    css = UI / "app.css"
    css.write_text(css.read_text(encoding="utf-8") + HIDE_CSS, encoding="utf-8")
    for name in ("support-wechat.png", "support-alipay.png"):
        image = UI / "images" / name
        if image.exists():
            image.unlink()
    print("donation QR UI stripped for phone build")


if __name__ == "__main__":
    main()
