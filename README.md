# Apps-Binary

A demo Python application that compiles to standalone binaries for **Windows (x86_64)** and **macOS (ARM64)** via GitHub Actions.

## What It Does

Displays system information in a nicely formatted table — useful for verifying the binary is running natively on the target platform.

```
+----------------+------------------------------------------+
| Field          | Value                                    |
+----------------+------------------------------------------+
| App Name       | Apps-Binary                              |
| App Version    | 1.0.0                                    |
| Platform       | macOS-15.0-arm64-arm-64bit               |
| Architecture   | arm64                                    |
+----------------+------------------------------------------+
```

## Run Locally

```bash
python app.py
```

## Build Locally

```bash
pip install -r requirements.txt
pyinstaller app.spec --noconfirm
./dist/apps-binary        # macOS
dist\apps-binary.exe      # Windows
```

## GitHub Release

The included GitHub Actions workflow (`.github/workflows/release.yml`) automatically:

1. **Builds** standalone binaries for Windows x86_64 and macOS ARM64
2. **Creates** a GitHub Release with the binaries attached

### How to Trigger a Release

```bash
git tag v1.0.0
git push origin v1.0.0
```

This pushes a version tag which triggers the workflow. The release will appear on the repo's **Releases** page with downloadable binaries.

## Project Structure

```
apps-binary/
├── .github/workflows/release.yml   # CI/CD: build + release
├── app.py                          # Main application
├── app.spec                        # PyInstaller build config
├── requirements.txt                # Python dependencies
├── .gitignore
└── README.md
```
