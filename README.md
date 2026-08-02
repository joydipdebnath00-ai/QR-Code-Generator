# QR Code Generator in Python

A simple and efficient **QR Code Generator** built with Python. This project allows users to generate QR codes from text, URLs, contact information, or any custom data and save them as image files.

## 📌 Features

* Generate QR codes instantly.
* Convert text, links, or any string into QR codes.
* Save QR codes as PNG images.
* Simple and beginner-friendly Python code.
* Lightweight and easy to customize.

## 🚀 Technologies Used

* Python 3
* `qrcode` Library
* `Pillow` Library

## 📂 Project Structure

```
QR-Code-Generator/
│
├── qr_generator.py
├── requirements.txt
├── generated_qr.png
└── README.md
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/QR-Code-Generator.git
cd QR-Code-Generator
```

### 2. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install qrcode[pil]
```

## ▶️ Usage

Run the Python file:

```bash
python qr_generator.py
```

Example:

```python
import qrcode

data = "https://github.com"

img = qrcode.make(data)
img.save("generated_qr.png")

print("QR Code generated successfully!")
```

After running the program, a file named **generated_qr.png** will be created in the project directory.

## 🖼 Example Output

Generate QR codes for:

* Website URLs
* Wi-Fi credentials
* Contact details
* Phone numbers
* Social media profiles
* Plain text messages

## 📦 Requirements

```txt
qrcode
Pillow
```

## 🔮 Future Improvements

* Add a GUI using Tkinter.
* Generate colored QR codes.
* Add logo embedding inside QR codes.
* Create a web version using Flask or Django.
* Batch QR code generation support.

## 🤝 Contributing

Contributions are welcome! Feel free to fork this repository, improve the code, and submit a pull request.

## 📜 License

This project is licensed under the **MIT License**.

## 👨‍💻 Author

**Joydip Deb Nath**

GitHub: https://github.com/joydipdebnath00-ai

If you found this project useful, don't forget to ⭐ star the repository.
