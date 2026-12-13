[app]
title = DILSHAD AI JARVIS
package.name = dilshadjarvis
package.domain = org.dilshad.ai
source.dir = .
source.include_exts = py,kv,png,jpg
version = 1.0.0
requirements = python3,kivy,requests
orientation = portrait
android.permissions = INTERNET,RECORD_AUDIO,CAMERA,READ_CONTACTS,CALL_PHONE,ANSWER_PHONE_CALLS,READ_PHONE_STATE
android.api = 35
android.minapi = 23
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1
