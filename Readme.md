
# Fake News Detector - README <img src="https://avatars.githubusercontent.com/u/80686842?v=4" width="45" align="right" alt="Prerit Agarwal">

## 📰 Project Overview
Fake News Detector is a machine learning web application that classifies news articles as either REAL or FAKE using Logistic Regression with TF-IDF vectorization. The system achieves **99% accuracy** on test data and provides a clean, modern web interface for user interaction.

## 🎯 Features
- **High Accuracy**: 99% classification accuracy on test dataset
- **Modern Web Interface**: Responsive, user-friendly UI with real-time feedback
- **Text Preprocessing**: Advanced NLP preprocessing (stemming, stopword removal, etc.)
- **Character Analysis**: Real-time character counter with validation

## 🏗️ Project Structure
```
fake-news-detector/
├── app/
│   ├── app.py              # Flask application
│   └── templates/
│       └── index.html      # Modern web interface
├── data/
│   └── raw/
│       └── fake_news.csv   # Kaggle dataset
├── model/
│   ├── logistic_model.pkl  # Trained model
│   └── vectorizer.pkl      # TF-IDF vectorizer
├── notebooks/
│   └── exploration.ipynb   # Model training notebook
├── src/
│   └── preprocess.py       # Text preprocessing module
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 📊 Dataset Information
- **Source**: Kaggle Fake News Dataset
- **Size**: ~50K, Original dataset with title and text columns
- **Labels**: 
  - `0`: Fake news
  - `1`: Real news
- **Preprocessing**: Dataset cleaned by removing null values

## 🤖 Model Details
- **Algorithm**: Logistic Regression
- **Vectorization**: TF-IDF with 5000 features
- **Accuracy**: 99.0%
- **Precision/Recall**: 99% for both classes
- **Confusion Matrix**:
  ```
  [[4676   42]
   [  39 4222]]
  ```

### Model Parameters
```python
LogisticRegression(
    C=1.0,
    dual=False,
    fit_intercept=True,
    intercept_scaling=1,
    max_iter=100,
    penalty='l2',
    random_state=None,
    solver='lbfgs',
    tol=0.0001,
    verbose=0,
    warm_start=False
)
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.12+
- pip package manager

### 1. Clone the Repository
```bash
git clone https://github.com/Prerit008/fake-news-detector
cd fake-news-detector
```

### 2. Create Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Download NLTK Data
```python
import nltk
nltk.download('stopwords')
```

## 💻 Usage

### Running the Web Application
```bash
cd app
python app.py
```
Then open your browser and navigate to: `http://localhost:5000`

### Training the Model
1. Update dataset (if needed):
   - Place new dataset at `data/raw/fake_news.csv`

2. Train model:
   - Open `notebooks/exploration.ipynb`
   - Run all cells to retrain the model
   - New model will be saved to `model/logistic_model.pkl`

### API Endpoint
- **URL**: `/` (Root endpoint)
- **Method**: POST
- **Parameters**: `news` (string containing news article)
- **Response**: HTML page with prediction result

## 🔧 Technical Implementation

### Text Preprocessing (`src/preprocess.py`)
```python
def preprocess_text(text):
    # 1. Convert to lowercase
    # 2. Remove non-alphabet characters
    # 3. Tokenize and remove stopwords
    # 4. Apply Porter stemming
    # 5. Return cleaned text
```

### Model Training Pipeline
1. **Data Loading**: Load CSV and handle missing values
2. **Feature Engineering**: Combine title + text into single content column
3. **Text Preprocessing**: Apply cleaning pipeline
4. **Vectorization**: TF-IDF with 5000 features
5. **Model Training**: Logistic Regression with default parameters
6. **Evaluation**: Accuracy, confusion matrix, classification report
7. **Serialization**: Save model and vectorizer as pickle files

### Flask Application (`app/app.py`)
```python
@app.route("/", methods=["GET", "POST"])
def home():
    # 1. Receive news text from form
    # 2. Preprocess text
    # 3. Vectorize using saved TF-IDF
    # 4. Predict using saved model
    # 5. Return result to template
```

## 📈 Performance Metrics
- **Accuracy**: 99.0%
- **Precision (Fake)**: 99%
- **Recall (Fake)**: 99%
- **Precision (Real)**: 99%
- **Recall (Real)**: 99%
- **F1-Score**: 99% for both classes

## 🛠️ Dependencies
```txt
numpy==2.3.5
pandas==2.3.3
scikit-learn==1.8.0
flask==3.1.2
nltk==3.9.2
joblib==1.5.3
matplotlib==3.10.8
seaborn==0.13.2
```

## 🧪 Testing
To test the model with custom text:
```python
from src.preprocess import preprocess_text
import joblib

# Load model and vectorizer
model = joblib.load("model/logistic_model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")

# Test with custom text
test_text = "Your news article here..."
processed = preprocess_text(test_text)
vectorized = vectorizer.transform([processed])
prediction = model.predict(vectorized)[0]
result = "REAL" if prediction == 1 else "FAKE"
print(f"Prediction: {result}")
```

## 🔍 Future Improvements
   - Regular dataset updates
   - Multilingual support
   - Domain-specific training (politics, health, finance)

## 📝 Notes
- The model performs best with articles containing at least 50 characters
- Preprocessing includes stemming which may affect certain domain-specific terms
- Real-time predictions typically take < 1 second
- The web interface includes character validation (50-5000 characters)

## 🤝 Contributing
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author
**Prerit Agarwal**
- GitHub: [Prerit008](https://github.com/Prerit008)
- Project Repository: [Fake News Detector](https://github.com/Prerit008/fake-news-detector)

## 🙏 Acknowledgments
- Kaggle for providing the dataset
- NLTK and scikit-learn communities
- Flask documentation and community support


---
**⭐ If you find this project useful, please give it a star on GitHub!**