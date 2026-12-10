[app]
title = Jos-Cris
package.name = joscris
package.domain = org.joscris
source.dir = .
source.include_exts = py,png,jpg
version = 1.0
requirements = python3,kivy,pyjnius
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/logo.png
presplash.filename = %(source.dir)s/logo.png
android.api = 34
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a

[buildozer]
log_level = 2
warn_on_root = 1
