# PenBox Mobile 3.0

A mobile-first penetration testing and security analysis tool for Android devices.

## 🎯 Overview

PenBox Mobile 3.0 allows security researchers and developers to perform network reconnaissance and vulnerability scanning directly from an Android device.

## ✨ Features

### Scanning Modules
- **Attack Surface Mapper** - Comprehensive scan combining multiple techniques
- **Subdomain Scanner** - Enumerate subdomains (api., dev., admin., etc.)
- **Port Scanner** - Check open ports (SSH, HTTP, HTTPS, etc.)
- **XSS Scanner** - Test for Cross-Site Scripting vulnerabilities
- **SSL Checker** - Inspect SSL/TLS certificates
- **HTTP Headers** - Analyze security headers (CSP, HSTS)
- **Tech Detector** - Identify underlying technology stack
- **Directory Brute** - Find sensitive directories (/admin, /backup)

## 🛠️ Technology Stack

- **Android (Java)** - UI, input validation, background threading
- **Python** - Network operations using requests, socket, ssl
- **Chaquopy** - Python-Java bridge for native execution
- **Gradle 8.4.0** - Build system
- **Min SDK** - API 24 (Android 7.0+)

## 📦 Installation

### Prerequisites
- Android Studio
- Android SDK 24+
- JDK 8+

### Build Steps

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/penbox-mobile-3.0.git
cd penbox-mobile-3.0
```

2. Open in Android Studio

3. Sync Gradle files

4. Build APK:
```
Build → Build Bundle(s)/APK(s) → Build APK(s)
```

5. Install on device:
```bash
adb install app/build/outputs/apk/debug/app-debug.apk
```

## 🚀 Usage

1. Launch PenBox Mobile 3.0
2. Enter target domain or IP address
3. Select scanning module from dropdown
4. Tap "Start Scan"
5. View results in terminal-style console

## 📱 Permissions

- `INTERNET` - Network scanning operations
- `ACCESS_NETWORK_STATE` - Connectivity checks

## ⚠️ Disclaimer

**For authorized security testing and educational purposes only.**

Using this tool on targets without explicit permission is illegal and unethical. Always obtain proper authorization before conducting security assessments.

## 📄 License

MIT License - Use at your own risk.

## 🤝 Contributing

Contributions welcome! Please open an issue or submit a pull request.

## 📧 Contact

For questions or support, open an issue on GitHub.
