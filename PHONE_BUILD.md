# Phone build (Redmi K90 Pro Max)

This fork adds a phone-oriented CI build of the Hongguo TV client:

- `.github/workflows/ci.yml`
  - runs `scripts/strip_support_ui.py` after all tests and before the Go core is
    built, so the embedded frontend ships without the donation QR UI
  - uploads `app-standard-debug.apk` and `app-mpv-debug.apk` as the
    `hongguo-tv-phone-debug-apk` workflow artifact (kept 7 days)
- `scripts/strip_support_ui.py`
  - appends CSS that hides the sidebar donation entry, support page, QR modal
    and diagnostics support block
  - deletes the bundled `support-wechat.png` / `support-alipay.png` QR images
    from the packaged UI assets
- `android/app/src/main/AndroidManifest.xml`
  - locks `MainActivity` to landscape so the TV layout stays correct on a phone

Download the APK from the CI run artifact, then install it on the phone.
