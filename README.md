# Cyber Threat Intelligence & Anomaly Detection

## Project Overview
This project focuses on detecting suspicious network traffic and identifying cyber attacks using Machine Learning.

The project uses the **UNSW-NB15 dataset** to analyze network traffic and classify it as normal or attack traffic. A Random Forest classification model is trained and evaluated, and the results are presented through an interactive Power BI dashboard.

## Project Objectives
- Analyze network traffic data.
- Identify normal and malicious network activities.
- Build a Machine Learning model for cyber attack detection.
- Evaluate model performance using an independent test dataset.
- Visualize detection results using Power BI.

## Technologies Used
- Python 3.13
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Random Forest Classifier
- Power BI
- Git and GitHub

## Dataset
The project uses the **UNSW-NB15 dataset**, which contains normal network traffic and different categories of cyber attacks.

The dataset includes network features such as protocol, service, packet counts, data transfer rates, and attack categories.

Dataset files are not included in this repository because of their size. Download them from the official source:

[UNSW-NB15 Dataset – UNSW Canberra](https://research.unsw.edu.au/projects/unsw-nb15-dataset)

Place the training and testing CSV files inside the `Dataset` folder.

## Machine Learning Model
A Random Forest Classifier is used to classify network traffic into two categories:

- Normal Traffic
- Attack Traffic

The model was trained using an 80/20 stratified train-test split and evaluated separately on the official testing dataset.

## Model Performance

**Official test dataset results:**

| Metric | Result |
|---|---:|
| Accuracy | 89.38% |
| Attack Detection Recall | 97.49% |
| Correctly Detected Attacks | 44,194 |
| False Positives | 7,604 |
| False Negatives | 1,138 |
| True Negatives | 29,396 |

The model achieved a high attack detection recall, meaning it successfully identified most of the actual attack traffic in the official test dataset.

## Power BI Dashboard
An interactive Power BI dashboard was developed to visualize:

- Total actual cyber attacks
- Correctly detected attacks
- Attack detection rate
- False positives and false negatives
- True negatives
- Cyber attack category distribution
- Machine Learning confusion matrix

The dashboard helps users understand the model's detection performance.

## Project Structure

```text
Cyber_Threat_Intelligence/
│
├── Dataset/
│   ├── UNSW_NB15_training-set.csv
│   └── UNSW_NB15_testing-set.csv
│
├── Machine_Learning/
│   ├── 01_data_preprocessing.py
│   ├── 02_train_model.py
│   ├── 03_evaluate_official_test.py
│   └── 04_export_predictions.py
│
├── PowerBI_Dashboard/
│   ├── Cyber_Threat_Intelligence_Final.pbix
│   └── model_predictions.csv
│
├── Python_Analysis/
│   ├── 01_dataset_exploration.py
│   └── attack_distribution.png
│
├── .gitignore
└── README.md
```

## How to Run the Project

1. Clone this repository:

```bash
git clone https://github.com/Mahimn1107/Cyber-Threat-Intelligence.git
```

2. Open the project folder:

```bash
cd Cyber-Threat-Intelligence
```

3. Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

4. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

5. Download the UNSW-NB15 dataset and place the CSV files inside the `Dataset` folder.

6. Run the Python scripts in the following order:

```bash
python Python_Analysis/01_dataset_exploration.py
python Machine_Learning/01_data_preprocessing.py
python Machine_Learning/02_train_model.py
python Machine_Learning/03_evaluate_official_test.py
python Machine_Learning/04_export_predictions.py
```

## Key Learning Outcomes
- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Machine Learning model development
- Model evaluation and performance analysis
- Cyber attack detection
- Power BI dashboard development
- Git and GitHub project management

## Author

**Mahimn Trivedi**

GitHub: [Mahimn1107](https://github.com/Mahimn1107)

---

*This project was developed for learning and portfolio purposes.*
