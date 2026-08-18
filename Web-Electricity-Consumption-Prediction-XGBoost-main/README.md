# ⚡ Electricity Consumption Prediction Using XGBoost

A machine learning web application that estimates electricity consumption in kilowatt-hours using smart-meter, weather, historical-consumption, and time-based information.

The project uses an XGBoost Regression model and provides a three-page Django interface containing:

- Dashboard.
- Prediction.
- Evaluation.

Users can enter electricity-related input values, load sample data, generate a consumption estimate, and review the model's performance through charts and regression metrics.

## 📌 Project Description

Electricity usage changes according to several conditions, including temperature, humidity, wind speed, previous consumption, and time of day.

This project learns patterns from historical smart-meter data and uses them to estimate future electricity consumption.

The timestamp column is converted into useful calendar features such as year, month, hour, minute, and day of the week. Since the data is time-dependent, the training and testing portions are separated chronologically instead of randomly.

## 🎯 Project Objectives

The project aims to:

- Predict electricity consumption using machine learning.
- Apply XGBoost Regression to smart-meter data.
- Extract useful features from timestamp values.
- Preserve chronological order during evaluation.
- Measure prediction performance with regression metrics.
- Display feature-importance information.
- Integrate the trained model with Django.
- Provide a simple prediction form.
- Include sample input functionality.
- Visualize actual and predicted consumption values.

## 🧠 Machine Learning Model

### XGBoost Regression

XGBoost is a gradient-boosting algorithm that builds decision trees sequentially. Each new tree attempts to reduce the errors produced by the previous trees.

The model configuration used in this project is:

```python
XGBRegressor(
    n_estimators=200,
    learning_rate=0.05,
    max_depth=6,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42
)
```

### Configuration Summary

```text
Number of Boosting Rounds : 200
Learning Rate             : 0.05
Maximum Tree Depth        : 6
Row Subsample Ratio       : 0.8
Column Subsample Ratio    : 0.8
Random State              : 42
```

The exact training behavior depends on the installed XGBoost version and the other parameters used in `train_model.py`. [172][174]

## 📂 Dataset

The project uses:

```text
smart_meter_data.csv
```

The dataset contains smart-meter readings, environmental information, and electricity-consumption values.

| Column | Description |
|---|---|
| `Timestamp` | Date and time of the observation |
| `Temperature` | Temperature recorded at the observation time |
| `Humidity` | Humidity percentage |
| `Wind_Speed` | Wind-speed measurement |
| `Avg_Past_Consumption` | Average electricity consumption from previous observations |
| `Electricity_Consumed` | Target electricity consumption in kWh |

## ⚙️ Feature Engineering

The `Timestamp` column is converted to a datetime value. The following features are then extracted:

```text
Year
Month
Day
Hour
Minute
DayOfWeek
```

The final model features are:

```text
Temperature
Humidity
Wind_Speed
Avg_Past_Consumption
Year
Month
Day
Hour
Minute
DayOfWeek
```

The target variable is:

```text
Electricity_Consumed
```

The model returns the estimated consumption in:

```text
kWh
```

## 🔀 Chronological Train-Test Split

Electricity consumption is time-dependent, so the dataset is divided in chronological order:

```text
80% → Training Data
20% → Testing Data
```

The data is not shuffled. This helps prevent information from later observations being used to train a model that is evaluated on earlier observations.

For time-ordered data, validation methods should preserve the ordering of observations because ordinary random splitting can allow future information to influence the evaluation. [171]

## 📊 Evaluation Metrics

The model is evaluated using:

| Metric | Description |
|---|---|
| MAE | Average absolute difference between actual and predicted consumption |
| MSE | Average squared prediction error |
| RMSE | Square root of MSE, expressed in the target's unit |
| R² Score | Proportion of target variation explained by the model |

Lower MAE, MSE, and RMSE generally indicate smaller prediction errors. A higher R² score generally indicates that the model explains more variation in the target data.

The exact metric values depend on the dataset and the trained model.

## 📈 Visualizations

### Actual vs Predicted Consumption

This chart compares:

```text
Actual Electricity Consumption
```

with:

```text
Predicted Electricity Consumption
```

A reference line helps show how closely the predictions follow the actual values.

The application may display the first 100 test observations for a clearer chart while calculating metrics on the full test set.

### Feature Importance

The feature-importance chart displays the relative importance of the model features.

Example features may include:

- Average past consumption.
- Wind speed.
- Humidity.
- Month.
- Hour.
- Minute.
- Day of the week.
- Temperature.
- Day.
- Year.

Feature importance describes how the trained model used the variables. It does not prove that a feature directly causes an increase or decrease in electricity consumption.

## 🌐 Django Web Interface

The application contains three main pages.

### Dashboard

The dashboard displays:

- Total dataset records.
- Number of input features.
- Training-record count.
- Testing-record count.
- MAE.
- MSE.
- RMSE.
- R² score.
- Model configuration.
- List of features used by the model.
- Navigation links to the other pages.

### Prediction

The Prediction page allows users to enter:

```text
Temperature
Humidity
Wind Speed
Average Past Consumption
Year
Month
Day
Hour
Minute
Day of Week
```

After submitting the form, the Django application sends the values to the XGBoost model and displays the estimated electricity consumption in kWh.

### Load Sample Input

The prediction page includes a sample-input option. It fills the form with predefined values so that users can test the application without entering every field manually.

## 🧪 Sample Input

A sample prediction record may contain:

```text
Temperature: 25.0
Humidity: 60.0
Wind Speed: 10.0
Average Past Consumption: 4.5
Year: 2024
Month: 6
Day: 15
Hour: 14
Minute: 0
Day of Week: 5
```

The displayed result depends on the trained model and dataset.

## 🏗️ Project Structure

```text
Web-Electricity-Consumption-Prediction-XGBoost/
│
├── electricity_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── predictor/
│   ├── migrations/
│   │   └── __init__.py
│   ├── static/
│   │   └── predictor/
│   │       ├── css/
│   │       │   └── style.css
│   │       └── js/
│   │           └── charts.js
│   ├── templates/
│   │   └── predictor/
│   │       ├── base.html
│   │       ├── dashboard.html
│   │       ├── prediction.html
│   │       └── evaluation.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── electricity_model.pkl
├── features.pkl
├── evaluation_data.pkl
├── smart_meter_data.csv
├── train_model.py
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

Update the structure so that it matches the files actually present in your project.

## 💾 Saved Model Files

| File | Purpose |
|---|---|
| `electricity_model.pkl` | Saved XGBoost regression model |
| `features.pkl` | Feature names and model-input configuration |
| `evaluation_data.pkl` | Saved metrics, prediction values, and chart data |
| `smart_meter_data.csv` | Smart-meter and environmental dataset |
| `train_model.py` | Training and evaluation script |
| `manage.py` | Django management file |

Use the exact filenames generated by your training script.

## 🛠️ Technologies Used

- Python.
- XGBoost.
- Scikit-learn.
- Pandas.
- NumPy.
- Django.
- HTML5.
- CSS3.
- JavaScript.
- Matplotlib.
- Chart.js.
- Joblib.
- Pickle.
- SQLite.

## ⚙️ Installation

### 1. Open the Project Folder

```bash
cd Web-Electricity-Consumption-Prediction-XGBoost
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

For Windows Command Prompt:

```bat
venv\Scripts\activate
```

For PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

If XGBoost is missing, install it with:

```bash
python -m pip install xgboost
```

## 🧠 Train the Model

To train the model separately, run:

```bash
python train_model.py
```

The training pipeline performs:

```text
Load Dataset
      ↓
Convert Timestamp
      ↓
Extract Time Features
      ↓
Select Model Features
      ↓
Chronological Train-Test Split
      ↓
Train XGBoost Regressor
      ↓
Generate Predictions
      ↓
Calculate Evaluation Metrics
      ↓
Calculate Feature Importance
      ↓
Save Model Files
```

The generated files may include:

```text
electricity_model.pkl
features.pkl
evaluation_data.pkl
```

## 🗄️ Apply Django Migrations

```bash
python manage.py migrate
```

## ▶️ Start the Django Application

```bash
python manage.py runserver
```

Open the local address shown in the terminal, usually:

```text
http://127.0.0.1:8000/
```

## 🔄 Application Workflow

```text
Smart-Meter Dataset
        ↓
Timestamp Processing
        ↓
Time-Based Feature Extraction
        ↓
Feature Selection
        ↓
Chronological Data Split
        ↓
XGBoost Regression
        ↓
Prediction and Evaluation
        ↓
Model Serialization
        ↓
Django Integration
        ↓
Dashboard, Prediction, and Evaluation
```

## 🔐 Input Validation

The prediction form validates values before sending them to the model.

Examples include:

| Input | Expected Range or Format |
|---|---|
| `Month` | 1–12 |
| `Day` | 1–31 |
| `Hour` | 0–23 |
| `Minute` | 0–59 |
| `DayOfWeek` | 0–6 |
| `Temperature` | Numeric value |
| `Humidity` | Numeric percentage |
| `Wind_Speed` | Numeric value |
| `Avg_Past_Consumption` | Numeric value |

The exact limits should match the validation rules implemented in the Django view.

## 📚 Key Concepts Demonstrated

This project demonstrates:

- Regression.
- XGBoost.
- Gradient boosting.
- Timestamp feature extraction.
- Time-based feature engineering.
- Chronological train-test splitting.
- Model evaluation.
- MAE.
- MSE.
- RMSE.
- R² score.
- Feature importance.
- Model serialization.
- Django integration.
- Interactive chart rendering.
- Frontend and backend communication.

## 🔮 Future Improvements

Possible improvements include:

- Add real-time smart-meter integration.
- Support multi-step future forecasting.
- Store prediction history.
- Add user authentication.
- Add weather API data.
- Retrain the model automatically.
- Tune the XGBoost hyperparameters.
- Compare XGBoost with Random Forest and LightGBM.
- Add SHAP explanations.
- Add interactive Plotly charts.
- Deploy the application online.
- Add alerts for unusually high consumption.
- Include lag and rolling-average features.

## ⚠️ Important Note

This application is intended for educational and demonstration purposes.

Predictions are estimates based on historical data and should not be treated as guaranteed electricity forecasts. Real-world performance may change because of weather conditions, household behavior, equipment changes, meter accuracy, and data quality.

## 👨‍💻 Author

**Kalam Khan**

Machine Learning and Web Development Project