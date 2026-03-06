# PenBox Mobile - Android Studio Setup

## Prerequisites
- Android Studio installed
- Android SDK 21+ 
- Chaquopy plugin for Python integration

## Setup Steps

### 1. Create New Android Studio Project
1. Open Android Studio
2. Create new project with Empty Activity
3. Set package name: `com.penbox.mobile`
4. Set minimum SDK: API 21

### 2. Add Chaquopy Plugin
In project-level `build.gradle`:
```gradle
buildscript {
    dependencies {
        classpath 'com.chaquo.python:chaquopy:13.0.0'
    }
}
```

In app-level `build.gradle`:
```gradle
apply plugin: 'com.chaquo.python.android'
```

### 3. Copy Files
Copy these files to your Android Studio project:
- `AndroidManifest.xml` → `app/src/main/`
- `MainActivity.java` → `app/src/main/java/com/penbox/mobile/`
- `activity_main.xml` → `app/src/main/res/layout/`
- `penbox_scanner.py` → `app/src/main/python/`

### 4. Build APK
1. Click Build → Build Bundle(s)/APK(s) → Build APK(s)
2. APK will be in `app/build/outputs/apk/debug/`

## Features
- All PenBox modules integrated
- Native Android UI
- Python backend with Chaquopy
- Network scanning capabilities
- Professional security analysis

## Permissions
- INTERNET - For network scanning
- ACCESS_NETWORK_STATE - For connectivity checks