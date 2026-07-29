# 🔒 Image Encryption & Decryption Tool

A web-based **Image Encryption & Decryption Tool** developed using **Python Flask** that enables users to securely encrypt and decrypt images using different image encryption techniques. The application provides an easy-to-use interface where users can upload an image, choose an encryption algorithm, enter a secret key, and download the processed image.



## 🚀 Features

* Upload images for encryption or decryption
* Three encryption methods:

  * XOR Encryption
  * Swap Permutation
  * XOR + Swap
* Encrypt and decrypt using the same secret key
* Image preview before and after processing
* Download the processed image
* Simple, responsive, and user-friendly interface



## 🛠️ Technologies Used

**Backend**

* Python
* Flask
* Pillow (PIL)

**Frontend**

* HTML5
* CSS3
* JavaScript



## 📂 Project Structure


Image-Encryption-Tool/
│── app.py
│── index.html
│── styles.css
│── script.js
│── requirements.txt
│── README.md


## 🔐 Encryption Algorithms

### XOR Encryption

Encrypts image pixels using a secret key. The same key is required to decrypt the image.

### Swap Permutation

Randomly rearranges image pixels based on a key-generated sequence. The original image can only be restored using the correct key.

### XOR + Swap

Combines XOR encryption with pixel swapping to provide an additional layer of security.



## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Image-Encryption-Tool.git
```

Move into the project directory:

```bash
cd Image-Encryption-Tool
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📖 How to Use

1. Upload an image.
2. Select an encryption algorithm.
3. Enter a secret key.
4. Choose **Encrypt** or **Decrypt**.
5. Click **Process**.
6. Preview and download the processed image.

---

## 📸 Screenshots

Add screenshots of your application here.

```
screenshots/
├── home.png
├── encrypted.png
└── decrypted.png
```

---

## 📦 Requirements

* Python 3.x
* Flask
* Pillow

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## 🎯 Project Objectives

* Learn image encryption techniques.
* Understand pixel-level image processing.
* Build a Flask-based web application.
* Implement secure image encryption and decryption.
* Integrate frontend and backend technologies.

---

## 🔮 Future Improvements

* AES encryption support
* Drag & Drop image upload
* Multiple image processing
* User authentication
* Cloud storage integration
* Encryption history

---

## 👩‍💻 Author

**Kinjal Varmora**

