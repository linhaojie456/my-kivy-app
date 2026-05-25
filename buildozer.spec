[app]

# (str) Title of your application
title = My Kivy App

# (str) Package name
package.name = myapp

# (str) Package domain (needed for android/ios packaging)
package.domain = org.test

# (source.dir) Source code where the main.py live
source.dir = .

# (list) Source includes patterns, let the build process to include
# given patterns into the source tree
# (list) Source excludes patterns, let the build process to exclude
# given patterns from the source tree
#source.exclude_exts = spec

# (list) List of inclusions using pattern matching
#source.include_patterns = assets/*,images/*.png

# (list) Source excludes patterns, let the build process to exclude
# given patterns from the source tree
#source.exclude_patterns = tests/*, bin/*

# (list) List of directory to search for source files
# (str) Application versioning (method 1)
version = 0.1

# (str) Application versioning (method 2)
# version.regex = __version__ = ['"](.*)['"]
# version.filename = %(source.dir)s/main.py

# (list) Application requirements
# comma separated e.g. requirements = sqlite3,kivy
requirements = python3,kivy

# (str) Supported orientation (landscape, portrait or all)
orientation = portrait

# (list) Permissions
android.permissions = INTERNET

# (int) Target Android API, should be as high as possible.
android.api = 31

# (int) Minimum API your APK will support.
android.minapi = 21

# (int) Android SDK version to use
android.sdk = 31

# (str) Android NDK version to use
android.ndk = 25b

# (bool) Use --private data storage (True) or --dir public storage (False)
#android.private_storage = True

# (str) Android app theme, default is ok for Kivy-based app
# android.theme = "@android:style/Theme.NoTitleBar"

# (bool) Copy library instead of making a libpymodules.so
android.copy_libs = 1

# (str) The Android arch to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
android.archs = arm64-v8a

# (bool) enable AndroidX support
android.enable_androidx = True

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (str) Presplash of the application (image or drawable resource path)
# This represent the presplash screen with title and icon of your application
#presplash.filename = %(source.dir)s/data/presplash.png

# (list) Permissions
#android.permissions = INTERNET

# (list) Android features to declare
#android.features = android.hardware.usb.host

# (int) Target Android API, should be as high as possible.
#android.api = 28

# (int) Minimum API your APK will support.
#android.minapi = 21

# (int) Android SDK version to use
#android.sdk = 28

# (str) Android NDK version to use
#android.ndk = 19d

# (bool) Use --private data storage (True) or --dir public storage (False)
#android.private_storage = True

# (str) Android app theme, default is ok for Kivy-based app
# android.theme = "@android:style/Theme.NoTitleBar"

# (bool) Copy library instead of making a libpymodules.so
#android.copy_libs = 1

# (str) The Android arch to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
#android.archs = arm64-v8a, armeabi-v7a

# (bool) Enable AndroidX support
#android.enable_androidx = True

# (bool) Indicate if the application should be fullscreen or not
#fullscreen = 0

# (str) Presplash of the application (image or drawable resource path)
# This represent the presplash screen with title and icon of your application
#presplash.filename = %(source.dir)s/data/presplash.png

# (list) Permissions
#android.permissions = INTERNET

# (list) Android features to declare
#android.features = android.hardware.usb.host

#############################################
# Build configuration
#############################################

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning upon buildozer exceptions
warn_on_root = 1

# (str) Path to build artifact storage, absolute or relative to spec file
# build_dir = ./.buildozer

# (str) Path to build output (i.e. where to put the built APK)
# bin_dir = ./bin

android.accept_sdk_license = True
pypi_mirror = https://pypi.tuna.tsinghua.edu.cn/simple
