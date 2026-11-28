[app]

title = Frog Game
package.name = froggame
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,wav,ogg,mp3

version = 0.1

requirements = python3==3.10.12,hostpython3==3.10.12,pygame

orientation = landscape
fullscreen = 1

android.accept_sdk_license = True
android.api = 33
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a

p4a.branch = master

[buildozer]

log_level = 2
warn_on_root = 1
