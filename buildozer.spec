[app]
title = iOS Camera
package.name = ioscamera
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
version = 1.0.0

# ИСПРАВЛЕНО: Жестко фиксируем Python 3.11.9 для совместимости с C-модулями Kivy
requirements = python3==3.11.9, hostpython3==3.11.9, kivy==2.3.0, plyer, pyjnius, android

orientation = portrait
fullscreen = 1
android.permissions = CAMERA, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE
android.api = 33
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.build_tools_version = 33.0.2
android.ndk = 25b
