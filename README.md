# Marine Mammal Species Classification using Deep Learning 🐋

**Academic Project:** Bachelor’s Thesis / Final Year Project
**Date:** April 2024
**Status:** Completed

---

## Abstract
This research project focuses on the automated classification of marine mammal vocalizations using **Convolutional Neural Networks (CNNs)**. By converting raw audio signals into time-frequency representations (Log-Mel Spectrograms), the system leverages computer vision techniques to identify species with high accuracy. The final deliverable is a full-stack **Django web application** that allows researchers to upload `.wav` files, visualize signal properties in real-time, and receive species predictions.

## Research Objectives
* To analyze the effectiveness of **Spectrograms** and **MFCCs** (Mel-frequency cepstral coefficients) as feature extractors for marine bioacoustics.
* To train and evaluate deep learning architectures (CNNs) on the **Watkins Marine Mammal Sound Database**.
* To develop a user-friendly interface for marine biologists to visualize and classify audio data without coding expertise.

## Methodology

### 1. Dataset
The model was trained on the **Watkins Marine Mammal Sound Database**, a comprehensive collection of marine mammal vocalizations.
* **Source:** Woods Hole Oceanographic Institution.
* **Classes:** Includes species such as *Physeter macrocephalus* (Sperm Whale), *Tursiops truncatus* (Bottlenose Dolphin), and others.
* **Preprocessing:** Audio files were trimmed, denoised, and normalized before feature extraction.

### 2. Feature Extraction Pipeline
Raw audio signals are 1D arrays, which are not optimal for standard CNN input. This project utilizes a pipeline to convert audio into 2D visual representations:
* **Short-Time Fourier Transform (STFT):** Converts signals from the time domain to the frequency domain.
* **Log-Mel Spectrograms:** Perceptually relevant representation of sound power.
* **MFCCs:** Captures the timbral texture of the sound.

> *Code Reference:* Feature extraction logic is implemented in `Watkins.ipynb` and `app/views.py`.

### 3. Model Architecture
The core classifier is a **Convolutional Neural Network (CNN)** designed to recognize patterns in spectrogram images.
* **Input:** 224x224x3 Mel-Spectrogram Images.
* **Backbone:** Investigated architectures including **MobileNetV2** (for efficiency) and custom CNN layers.
* **Loss Function:** Categorical Crossentropy.
* **Optimizer:** Adam.

### 4. Web Application (Django)
The model is deployed via a Django framework to provide an interactive dashboard.
* **Backend:** Handles file uploads and runs inference using TensorFlow/Keras.
* **Frontend:** Renders dynamic charts (Waveforms, Spectrograms) using **Matplotlib** and serves them as static assets.
* **Database:** SQLite (dev) / PostgreSQL (prod) for storing upload history and metadata.

## Key Features
* **Audio Dashboard:** Visualizes the raw Waveform, Log-Mel Spectrogram, and Spectral Centroid of uploaded files.
* **Inference Engine:** Returns top-3 species predictions with confidence scores.
* **History Tracking:** Saves past analysis results for review.
* **Label Studio Integration:** Includes hooks for data annotation workflows.

## Tech Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Core** | Python 3.11 | Primary programming language |
| **Web Framework** | Django 4.2 | Full-stack web application |
| **ML Framework** | TensorFlow / Keras | Model training and inference |
| **Audio Processing** | Librosa | Feature extraction (STFT, MFCC) |
| **Data Handling** | NumPy / Pandas | Matrix operations |
| **Visualization** | Matplotlib / Seaborn | Generating static plot images |

## Installation & Setup

### Prerequisites
* Python 3.10+
* Virtual Environment (Recommended)

### Steps
1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/alexhoangm/marine-audio-classifier.git](https://github.com/alexhoangm/marine-audio-classifier.git)
    cd marine-audio-classifier
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Apply Database Migrations**
    ```bash
    python manage.py migrate
    ```

4.  **Run the Server**
    ```bash
    python manage.py runserver
    ```
    Access the dashboard at `http://127.0.0.1:8000/`.

## Results
* **Training Accuracy:** ~95% (on validation set)
* **Test Accuracy:** ~92%
* *Note: Detailed confusion matrices and loss curves can be found in the `notebooks/Watkins.ipynb` file.*

## 📚 References
1.  Watkins, W. A. (2001). "The Watkins Marine Mammal Sound Database." Woods Hole Oceanographic Institution.
2.  LeCun, Y., et al. (1989). "Backpropagation Applied to Handwritten Zip Code Recognition." (Foundational CNN paper).

---
*Developed by Minh Hoang Quach as part of the Bachelor of Science in Data Science & Analytics.*