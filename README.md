# Auto Image Flow (AIF) 📸 ⚡

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

> **A high-performance Python CLI that automatically watches, processes, and optimizes e-commerce product photos.**

## 🎯 The Problem Solved

Small business owners and e-commerce managers spend countless hours manually dropping product photos into Photoshop to remove backgrounds, resize to a perfect square, and save for web. **Auto Image Flow** fully automates this pipeline on your local machine.

## ✨ Features

1. **Automated Folder Watcher**: Instantly detects new images via OS-level file system events (`watchdog`).
2. **AI Background Removal**: Uses state-of-the-art AI (`rembg`) to accurately clear the background from product shots.
3. **Smart Squaring**: Automatically centers the product and pads the remaining space with a consistent white background (1080x1080).
4. **WebP Compression**: Outputs the final image using modern `.webp` formatting for extremely fast page loading times.
5. **Rich Terminal UI**: Beautiful, organized logs that clearly show success/failure rates.

## 🛠️ Tech Stack

* **Python 3.9+**
* **Pillow** (Image processing and sizing)
* **Rembg** (Neural network background removal)
* **Watchdog** (Event-driven filesystem monitoring)
* **Rich** (Advanced terminal formatting)

## 🚀 Getting Started

### 1. Installation

Clone the repo and use Poetry/Pip to install dependencies:

```bash
python -m venv venv
venv\Scripts\activate
pip install -e .
```

### 2. Usage

Simply run the script in your terminal!

```bash
# This starts listening to the default 'input_images' folder
python -m auto_image_flow.main
```

Now, drag and drop any `.jpg` or `.png` into the `input_images/` folder. The app will immediately intercept it, process it, and spit out the beautiful WebP version into `output_images/`.

---

*Part of the [GitHub Portfolio Project Suite]*
