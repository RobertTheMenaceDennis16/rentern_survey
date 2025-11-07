import pandas as pd
import matplotlib.pyplot as plt
import numpy as np





# -----------------------------
# start visualization document
# -----------------------------
print('-' * 50)
print("Loading the student_survey.csv file into a DataFrame...")
sudent_survey_df = pd.read_csv('student_survey.csv')
print(sudent_survey_df.head()) # Display the first few rows
print(sudent_survey_df.describe()) # Summary statistics
print(sudent_survey_df.info())  # Data types and non-null counts

print('-' * 50)
print("DataFrame loaded successfully:")
business_survey_df = pd.read_csv('business_survey.csv')
print(business_survey_df.head())
print(business_survey_df.describe())
print(business_survey_df.info())
