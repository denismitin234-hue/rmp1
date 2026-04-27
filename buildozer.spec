[app]

# (str) Title of your application
title = Рисовалка

# (str) Package name
package.name = risovalka

# (str) Package domain (reverse domain)
package.domain = org.example

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas

# (list) Application requirements
requirements = python3,kivy,https://github.com/kivymd/KivyMD/archive/master.zip

# (str) Android API level (e.g. android.api = 31)
android.api = 33

# (int) Minimum API level (android:minSdkVersion)
android.minapi = 21

# (int) Android SDK version (android:targetSdkVersion)
android.sdk = 33

# (str) Android NDK version (e.g. android.ndk = 25b)
android.ndk = 25b

# (list) Android permissions
android.permissions = INTERNET

# (str) Presplash of the application
# presplash.filename = %(source.dir)s/presplash.png

# (str) Icon of the application
# icon.filename = %(source.dir)s/icon.png

# (str) Supported orientation (one of: sensor, landscape, portrait)
orientation = portrait

# (bool) Indicates whether the app should be fullscreen or not
fullscreen = 0

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (str) Android NDK directory (if empty, it will be automatically downloaded.)
android.ndk_path = 

# (str) Android SDK directory (if empty, it will be automatically downloaded.)
android.sdk_path = 

# (str) ANT directory (if empty, it will be automatically downloaded.)
android.ant_path = 

# (bool) If True, then skip trying to update the Android sdk
# android.skip_update = False

# (bool) If True, then automatically accept SDK license
android.accept_sdk_license = True

