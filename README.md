# Safety Vision

A computer vision safety system that detects dangerous objects (knives, scissors) using YOLOv8 and sends WhatsApp alerts.

## Features

- Real-time object detection using YOLOv8
- WhatsApp Web integration via Selenium
- Detects knives and scissors
- Cooldown system to prevent alert spam
- Single persistent browser window (no tab spam)

## Requirements

- Python 3.8+
- Webcam
- Microsoft Edge browser (pre-installed on Windows)
- WhatsApp account

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/safety-vision.git
cd safety-vision
```

2. Create a virtual environment:
```bash
python -m venv .venv
```

3. Activate the virtual environment:
```bash
# Windows
.venv\Scripts\activate
```

4. Install dependencies:
```bash
pip install opencv-python ultralytics selenium
```

## Configuration

1. Open `main.py`
2. Update the `PHONE_NUMBER` variable with your target WhatsApp number (include country code):
```python
PHONE_NUMBER = "+919876543210"  # Replace with your number
```

## Usage

### Windows
Simply run the batch file:
```bash
.\run.bat
```

Or manually:
```bash
.venv\Scripts\python.exe main.py
```

### Steps
1. The app will open Microsoft Edge automatically
2. Scan the QR code to log in to WhatsApp Web
3. The app will navigate to your contact's chat
4. Point your webcam at objects to detect
5. Press 'q' to quit

## How It Works

- **Detection**: Uses YOLOv8s model to detect objects in real-time
- **Alert System**: Sends WhatsApp messages when dangerous objects are detected
- **Cooldown**: 5-second cooldown between alerts to prevent spam

## Project Structure

```
Safety Vision/
├── main.py           # Main application entry point
├── detector.py       # YOLOv8 detection logic
├── notifier.py       # WhatsApp notification system
├── run.bat          # Windows launcher script
└── .gitignore       # Git ignore rules
```

## Notes

- The first run will download the YOLOv8s model (~20MB)
- Chrome is not required; the app uses Microsoft Edge
- Gun detection is not included (requires custom model)

## License

MIT License
