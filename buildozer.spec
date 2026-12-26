
[app]

title = My Android App
package.name = myapp
package.domain = org.motuma

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0

requirements=python3,kivy,kivymd

orientation = portrait
fullscreen = 0

android.permissions = INTERNET
android.api = 35
android.minapi = 21
android.accept_sdk_license = True
android.build_tools_version = 35.0.0
[buildozer]

log_level = 2
warn_on_root = 1
