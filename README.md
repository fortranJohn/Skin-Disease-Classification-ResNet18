# 🩺 Skin Disease Classification using Deep Learning

A deep learning-powered web application for classifying skin lesions from dermoscopic images using **Transfer Learning** with **ResNet18**.

The project provides a complete machine learning pipeline—from data preprocessing and model training to deployment through a Flask REST API—allowing users to upload an image and receive a predicted skin lesion class with a confidence score.

---

## 📌 Table of Contents

- Project Overview
- Features
- Demo
- Project Architecture
- Folder Structure
- Dataset
- Model Architecture
- Training Pipeline
- Technologies Used
- Installation
- Running the Project
- API Documentation
- Model Performance
- Current Limitations
- Future Improvements
- Lessons Learned
- License

---

# 📖 Project Overview

Skin cancer is among the most common forms of cancer worldwide. Early identification of suspicious lesions can significantly improve treatment outcomes.

This project leverages **Deep Learning** and **Transfer Learning** to classify dermoscopic skin lesion images into one of seven diagnostic categories using the **HAM10000 dataset**.

The application consists of:

- A PyTorch-trained CNN
- Flask REST API
- Image preprocessing pipeline
- Prediction endpoint
- Frontend interface (under development)

---

# ✨ Features

- Transfer Learning with ResNet18
- PyTorch model training
- Flask REST API
- Image preprocessing
- Softmax confidence scores
- Model checkpoint loading
- GPU training support via Google Colab
- Modular backend architecture

---

# 🏗 Project Architecture

```
                User Uploads Image
                        │
                        ▼
               Flask REST API
                        │
                        ▼
             Image Preprocessing
                        │
                        ▼
          ResNet18 Deep Learning Model
                        │
                        ▼
          Softmax Probability Scores
                        │
                        ▼
      Predicted Class + Confidence
```

---

# 📂 Project Structure

```
skin-disease-app/

│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── model.py
│   │   ├── utils.py
│   │   ├── config.py
│   │   └── __init__.py
│   │
│   ├── models/
│   │   └── skin_model.pt
│   │
│   └── requirements.txt
│
├── frontend/
│
├── notebooks/
│
├── screenshots/
│
├── README.md
└── LICENSE
```

---

# 🧠 Dataset

This project was trained using the **HAM10000 (Human Against Machine with 10000 Training Images)** dataset.

The dataset contains over **10,000 dermoscopic images** belonging to seven skin lesion categories.

| Label | Description |
|--------|-------------|
| akiec | Actinic Keratoses and Intraepithelial Carcinoma |
| bcc | Basal Cell Carcinoma |
| bkl | Benign Keratosis-like Lesions |
| df | Dermatofibroma |
| nv | Melanocytic Nevi |
| mel | Melanoma |
| vasc | Vascular Lesions |

---

# 🤖 Model Architecture

The classifier uses **Transfer Learning** with **ResNet18**.

Instead of training a CNN from scratch, the pretrained ImageNet weights were used and the final fully connected layer was replaced with a new classifier containing seven output neurons.

```
Input Image
      │
      ▼
ResNet18 Backbone
      │
      ▼
Global Features
      │
      ▼
Fully Connected Layer (7 Classes)
      │
      ▼
Softmax
      │
      ▼
Prediction
```

---

# ⚙️ Training Pipeline

The training pipeline includes:

- Image loading
- Data preprocessing
- Transfer learning
- Cross Entropy Loss
- Adam Optimizer
- GPU acceleration using Google Colab
- Checkpoint saving
- Model serialization

---

# 💻 Technologies Used

### Backend

- Python
- Flask
- Flask-CORS

### Deep Learning

- PyTorch
- Torchvision

### Data Science

- NumPy
- Pandas
- Scikit-Learn

### Image Processing

- Pillow
- OpenCV

### Visualization

- Matplotlib
- Seaborn

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/skin-disease-classification.git
```

Move into the project

```bash
cd skin-disease-classification
```

Install dependencies

```bash
pip install -r backend/requirements.txt
```

---

# ▶ Running the Backend

```bash
cd backend

python app/main.py
```

The Flask server starts on

```
http://127.0.0.1:5000
```

---

# 📡 API Documentation

## POST /predict

Accepts a skin lesion image and returns a prediction.

### Request

Content-Type

```
multipart/form-data
```

Body

```
file : image
```

---

### Response

```json
{
    "prediction": "nv",
    "confidence": 59.23
}
```

---

# 📊 Model Performance

Current implementation supports:

- Seven disease classes
- Confidence estimation
- Transfer Learning with ResNet18

Evaluation improvements such as confusion matrices, precision, recall, F1-score, and class balancing are actively being developed.

---

# ⚠ Current Limitations

This project is currently intended for educational and research purposes.

Known limitations include:

- No unknown-class detection
- Class imbalance in HAM10000
- External images may not generalize well
- Clinical validation has not been performed

This application must **not** be used for medical diagnosis.

---

# 🚀 Future Improvements

- Validation metrics
- Confusion matrix visualization
- Precision / Recall / F1-score reporting
- Class balancing
- Data augmentation
- Early stopping
- Learning-rate scheduling
- Unknown-class rejection
- Docker deployment
- Cloud deployment
- React frontend integration
- Mobile application support

---

# 📚 Lessons Learned

Throughout this project I gained practical experience in:

- Building custom PyTorch datasets
- Transfer Learning
- CNN architecture
- Model checkpointing
- GPU training using Google Colab
- Flask API development
- Image preprocessing
- REST API testing with Postman
- Deep Learning deployment
- Machine Learning debugging

---

# 📄 License

This project is licensed under the MIT License.

---

# 🙏 Acknowledgements

- HAM10000 Dataset
- PyTorch
- Flask
- Google Colab
- Torchvision