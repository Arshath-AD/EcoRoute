EcoRoute: AI-Powered CO2 Emissions Predictor

IBM Z Datathon 2025: Tech for Good

Team: Rockhorizon

This project was developed for the IBM Z Datathon 2025. Our mission was to address a key environmental challenge by leveraging the power of machine learning on the IBM Z platform.

1. Project Overview

EcoRoute is a machine learning model that accurately predicts CO2 emissions from vehicles based on their technical specifications. By providing a clear, data-driven measure of a vehicle's environmental impact, this tool empowers consumers, manufacturers, and policymakers to make more sustainable choices.

Our model analyzes key features of a vehicle and returns a highly accurate prediction of its CO2 emissions in grams per kilometer (g/km).

2. The Dataset

This project utilizes the "CO2 Emissions by Vehicles" dataset, which is publicly available on Kaggle. It contains detailed fuel consumption data and CO2 emission ratings for various vehicle models.

    Dataset Link:[ CO2 Emission by Vehicles on Kaggle](https://www.kaggle.com/datasets/debajyotipodder/co2-emission-by-vehicles )

3. Technical Implementation

The model was built in Python using the scikit-learn and pandas libraries. The entire development and execution were performed on an IBM Z LinuxONE Virtual Machine, demonstrating the project's readiness for enterprise-level deployment.

Methodology:

    Data Loading & Preprocessing: We loaded the dataset and selected key numeric features for prediction: Engine Size(L), Cylinders, and Fuel Consumption Comb (L/100 km).

    Model Training: We trained a RandomForestRegressor, a powerful and reliable ensemble learning model, on 80% of the dataset.

    Model Evaluation: The trained model was then tested on the remaining 20% of the data to evaluate its real-world performance.

4. Results

Our model achieved a high level of accuracy and is a strong proof-of-concept.

    Mean Absolute Error (MAE): 4.07 g/km

This result means that our model's predictions are, on average, off by only 4.07 grams per kilometer, making it a highly reliable tool for estimating a vehicle's carbon footprint.

5. How to Run the Project

To replicate our results, please follow these steps:

    Clone the repository:
    Bash

git clone https://github.com/Arshath-AD/EcoRoute.git
cd EcoRoute

Install dependencies:
Bash

pip install pandas scikit-learn

Run the script:
Ensure the CO2 Emissions_Canada.csv file is in the correct directory as specified in the script.
Bash

    python model.py

The script will execute all three phases (data loading, preprocessing, and model evaluation) and print the final Mean Absolute Error to the console.

6. Team Members

    Arshath (Project Lead & ML Architect)

    Riyas (MLOps & Deployment Lead)

    Rakshitha (Model Validation)

    Som (Data Engineering)

    Dhanistha (Project Storytelling)
