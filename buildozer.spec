[app]

title = Bangla Voice Assistant
package.name = banglavoiceassistant
package.domain = org.banglavoiceassistant

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json

version = 1.0

requirements = python3,kivy,kivymd,pyjnius

orientation = portrait

android.permissions = RECORD_AUDIO,INTERNET

android.api = 35
android.minapi = 23

fullscreen = 0

[buildozer]

log_level = 2
warn_on_root = 1
