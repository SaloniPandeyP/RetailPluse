# RetailPulse

## AI-Powered Customer Analytics & Demand Forecasting Platform

RetailPulse is a Data Science and Machine Learning project designed to help retail businesses analyze sales, understand customer behavior, predict demand, and manage inventory.

## Project Features

* Demand Forecasting
* Customer Segmentation
* Churn Prediction
* Inventory Optimization
* Sales Analytics
* Interactive Streamlit Dashboard

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* Streamlit
* Joblib
* Jupyter Notebook
* VS Code

## Project Structure

RetailPluse/

* app/

  * app.py
  * pages/

    * dashboard.py
    * forecast.py
    * customers.py
    * inventory.py
* data/

  * sales(1).csv
  * customers.csv
  * inventory.csv
* notebooks/

  * 01_Data_Cleaning.ipynb
  * 02_EDA.ipynb
  * 03_Customer_Segmentation.ipynb
  * 04_Demand_Forecasting.ipynb
  * 05_Churn_Prediction.ipynb
* models/

  * demand_model.pkl
  * churn_model.pkl
  * kmeans.pkl
* reports/

  * graphs/
  * Final_Report.pdf
* requirements.txt
* README.md

## Dataset

The project uses three datasets:

1. Sales Dataset
2. Customer Dataset
3. Inventory Dataset

## Machine Learning Models

### Customer Segmentation

KMeans clustering is used to divide customers into different customer groups based on customer age and total spending.

### Demand Forecasting

Random Forest Regressor is used to predict sales based on quantity and discount percentage.

### Churn Prediction

Random Forest Classifier is used to predict customer churn.

## Inventory Optimization

The inventory module compares current stock with reorder levels and generates restock alerts for low-stock products.

## Streamlit Dashboard

The RetailPulse dashboard contains the following pages:

* Home
* Dashboard
* Forecast
* Customers
* Inventory

## How to Run the Project

Install the required Python libraries:

pip install -r requirements.txt

Run the Streamlit application:

python -m streamlit run app/app.py

## Project Objective

The objective of RetailPulse is to help retail businesses make smarter data-driven decisions, understand customer behavior, improve customer retention, reduce stockouts, and analyze sales performance.

## Future Scope

* Prophet Demand Forecasting
* LSTM Models
* MLflow Integration
* Docker
* Kubernetes
* Cloud Deployment
* Real-Time Analytics
* Model Monitoring
* Drift Detection
* CI/CD Integration

## Author

Saloni Pandey

B.Tech – Computer Science & Engineering

## Conclusion

RetailPulse demonstrates the practical use of Data Science and Machine Learning in the retail industry. The project combines customer analytics, sales prediction, churn prediction, inventory analysis, and an interactive dashboard in a single platform.
