
[app]

title = Motuma Learning Network
package.name = motumalearning
package.domain = org.motuma

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas

version = 1.0

requirements = python3,kivy==2.3.1,kivymd==1.2.0

orientation = portrait
fullscreen = 0

android.permissions = INTERNET

android.api = 35
android.minapi = 21
android.ndk = 25b
android.build_tools_version = 35.0.0
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1

