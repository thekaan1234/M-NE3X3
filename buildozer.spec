[app]
title = MINE 3X3
package.name = mine3x3
package.domain = org.minegame
source.dir = .
source.include_exts = py,png,jpg,kv
version = 1.0
icon.filename = %(source.dir)s/icon.png
requirements = python3,pygame
p4a.bootstrap = pygame
orientation = landscape
fullscreen = 1

[buildozer]
log_level = 2
warn_on_root = 1

[android]
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.accept_sdk_license = True
