# Arabic Sentence Classification Project

This project implements an Arabic sentence classification system using deep learning. It categorizes Arabic sentences into four levels of complexity: Easy (سهل), Medium (متوسط), Hard (صعب), and Complex (معقد). The project includes a Streamlit-based web application with user authentication and a pre-trained RNN (LSTM) model.

## 🚀 Features

- **Arabic Text Classification**: Classifies Arabic sentences into four complexity levels.
- **User Authentication**: Secure Login and Registration system using SQLite.
- **Web Interface**: User-friendly GUI built with Streamlit.
- **Deep Learning Model**: Utilizes an LSTM-based Recurrent Neural Network (RNN) for high-accuracy text processing.

## 🛠️ Technology Stack

- **Frameworks/Libraries**: Python, Streamlit, TensorFlow/Keras, Pandas, NumPy, Scikit-learn, Joblib.
- **Database**: SQLite (for user management).
- **Model Architecture**: Long Short-Term Memory (LSTM) network.

## 📁 Project Structure

```text
├── arabic checker/           # Project assets and code
├── data/                    # Dataset files (.txt) for each category
│   ├── سهل.txt             # Easy sentences
│   ├── متوسط.txt           # Medium sentences
│   ├── صعب.txt             # Hard sentences
│   └── معقد.txt            # Complex sentences
├── deploy/                  # Deployment files
│   ├── gui/                 # Streamlit application source code
│   │   ├── run.py           # Entry point for the application
│   │   ├── login_register_app.py # Auth logic
│   │   ├── gui.py           # Main classification interface
│   │   ├── database.py      # SQLite database operations
│   │   └── models_load.py   # Model loading and prediction logic
│   └── models_weights/      # Pre-trained model weights and tokenizers
├── model.ipynb              # Jupyter notebook for model training research
├── my_database.db           # SQLite database file
├── run.txt                  # Simple run command reference
└── README.md                # Project documentation
```

## ⚙️ Installation & Usage

### Prerequisites
- Python 3.x
- Required libraries: `streamlit`, `tensorflow`, `pandas`, `numpy`, `joblib`, `scikit-learn`

### Running the Application

1. **Launch the starter script**:
   ```bash
   python deploy/gui/run.py
   ```
2. **Choose your action**:
   - Type `1` to run the Streamlit application (Login/Register).
   - Type `2` to view the user database.

Alternatively, you can run the Streamlit app directly:
```bash
streamlit run deploy/gui/login_register_app.py
```

## 🧠 Model Details

The classifier is based on an **RNN (LSTM)** architecture defined in `deploy/gui/models_load.py`:
- **Embedding Layer**: Projects input words into a 50-dimensional space.
- **LSTM Layer**: 64 units for sequence processing.
- **Dense Layers**: Includes a fully connected layer (256 units) with ReLU activation and Dropout (0.5).
- **Output Layer**: 4 units with Sigmoid activation for classification.

The model uses a tokenizer (`tok`) and label encoder (`le`) stored in `deploy/models_weights/` to preprocess Arabic text.

## 📊 Dataset

The training data is located in the `data/` directory, containing thousands of labeled Arabic sentences representing different linguistic complexity levels.
