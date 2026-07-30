[app]
title = s0d1a
package.name = s0d1a
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0.0

requirements = python3,kivy

orientation = portrait
osx.python_version = 3
osx.kivy_version = 2.2.0

fullscreen = 0

android.minapi = 21
android.api = 33
android.sdk = 34
android.ndk = 25b
android.gradle_dependencies = 

android.permissions = INTERNET

android.entrypoint = main.py

android.manifest.queries =

android.add_src =

android.add_aars =

android.add_jars =

android.gradle_source_dir =

android.add_libs_arm64 = 
android.add_libs_arm = 
android.add_libs_x86 = 
android.add_libs_x86_64 =

android.archs = arm64-v8a

android.accept_sdk_license = True

android.enable_androidx = True

p4a.branch = develop

p4a.local_recipes =

p4a.hook =

p4a.env =

p4a.setup_py =

[buildozer]
log_level = 2

warn_on_root = 1

arch = arm64-v8a
