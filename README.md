# Color Detection with Python and OpenCV

A real-time color detection app using Python, OpenCV, and the HSV colorspace.

## Features
- Real-time color detection via webcam
- HSV trackbars to fine-tune color ranges
- Supports 9 colors: blue, green, red, yellow, orange, purple, pink, white, black
- Keyboard shortcuts to switch between colors instantly
- Bounding box drawn around detected color regions

## Requirements
- Python 3.7+
- OpenCV
- NumPy

## Installation
```bash
git clone https://github.com/riyarraj05/colordetection-project.git
cd colordetection-project
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Usage
```bash
python color_detection.py
```

## Keyboard Controls
| Key | Color  |
|-----|--------|
| b   | Blue   |
| g   | Green  |
| r   | Red    |
| y   | Yellow |
| o   | Orange |
| p   | Purple |
| k   | Pink   |
| w   | White  |
| n   | Black  |
| q   | Quit   |

## Credits
Inspired by the tutorial: 
https://youtu.be/aFNDh5k3SjU?si=kyn4wBBShqurICTZ