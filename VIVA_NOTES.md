# Viva Notes — Credit Card Fraud Detection

Use these short answers to understand the project and explain it in your own words.

## Project basics

**1. What is your project?**  
A machine learning project that predicts whether a credit-card transaction is legitimate or fraudulent.

**2. What type of machine learning is used?**  
Supervised learning, because the dataset already has the correct class in the `Class` column.

**3. Is it classification or regression?**  
Classification, because the output is one of two classes: legitimate or fraud.

**4. What does Class mean?**  
`0` means legitimate and `1` means fraudulent.

**5. Which dataset is used?**  
The ULB / Worldline Credit Card Fraud Detection dataset. It originally contains 284,807 transactions and 492 fraud records.

**6. Why is the dataset imbalanced?**  
There are many more legitimate transactions than fraudulent transactions.

## The eight project phases

**7. What is data gathering?**  
Getting the dataset from its public source.

**8. What is data loading?**  
Reading the CSV file into Python using Pandas.

**9. What is EDA?**  
Exploratory Data Analysis. It means looking at the data to understand its rows, columns, summary statistics, and class counts.

**10. Which Pandas functions are used in EDA?**  
`head()` shows the first rows, `tail()` shows the last rows, `describe()` gives a statistical summary, and `value_counts()` counts class labels.

**11. What is data preprocessing?**  
Preparing the data before training. In this project, we remove duplicate rows and rows with missing values.

**12. Why do we not use TF-IDF?**  
TF-IDF converts text into numerical features. Our dataset is already numerical and has no text field.

**13. Why do we not remove stop words?**  
Stop words are common words in text. Our transaction dataset contains numerical values, not sentences or documents.

**14. What are V1 to V28?**  
They are anonymized numerical features produced using Principal Component Analysis (PCA).

**15. What is PCA?**  
Principal Component Analysis is a method that transforms data into a smaller set of numerical components. The original meanings of V1–V28 are not provided in this dataset.

**16. Why do we not use StandardScaler?**  
Random Forest uses decision-tree splits and does not require feature scaling.

**17. What is data splitting?**  
Dividing the prepared data into training data and testing data.

**18. What split is used?**  
80% training and 20% testing.

**19. What is stratified sampling?**  
It keeps approximately the same proportion of legitimate and fraudulent records in the training and testing sets.

## Random Forest

**20. Which algorithm does the final project use?**  
Random Forest Classifier. It is the only algorithm used by the final application.

**21. What is Random Forest?**  
It is an ensemble algorithm that builds multiple decision trees and combines their predictions.

**22. What does n_estimators=100 mean?**  
The Random Forest is built using 100 decision trees.

**23. Why was Random Forest selected?**  
In the initial comparison, Random Forest had the highest accuracy, precision, recall, and F1-score among the three tested algorithms. Therefore, it was selected for the final program.

## Model evaluation

**24. What is accuracy?**  
The proportion of all predictions that were correct.

**25. What is precision?**  
Of all transactions predicted as fraud, the proportion that were actually fraud.

**26. What is recall?**  
Of all actual fraudulent transactions, the proportion detected by the model.

**27. What is F1-score?**  
A score that combines precision and recall.

**28. What is a confusion matrix?**  
A table showing correct and incorrect predictions: true negatives, false positives, false negatives, and true positives.

**29. Why is accuracy not enough?**  
Because most transactions are legitimate. A model could predict nearly everything as legitimate and still have high accuracy while missing fraud.

**30. What is a false positive?**  
A legitimate transaction incorrectly predicted as fraud.

**31. What is a false negative?**  
A fraudulent transaction incorrectly predicted as legitimate.

## Application phase

**32. What is Flask?**  
A Python web framework used to create the small local webpage for testing transactions.

**33. What does Joblib do?**  
It saves the trained Random Forest model to a file and loads it later for predictions.

**34. Why is the GPU not used?**  
The Scikit-learn Random Forest in this project runs on the CPU. The dataset is manageable on the computer's CPU.

**35. Is this a real banking system?**  
No. It is a university project for learning and demonstration.

## One-minute project explanation

“My project is Credit Card Fraud Detection. It uses supervised machine learning to classify a transaction as legitimate or fraudulent. I use the ULB / Worldline dataset, which contains numerical transaction features. First, I gather and load the dataset. Then I perform basic EDA using Pandas functions such as head, tail, describe, and value_counts. In preprocessing, I remove duplicate records and rows with missing values. I do not use TF-IDF or stop-word removal because the dataset is numerical, not text. Next, I split the data into 80% training and 20% testing using stratified sampling. I train one Random Forest classifier with 100 trees. I evaluate it using accuracy, precision, recall, F1-score, and a confusion matrix. Finally, I save the model and use Flask to create a small local application that predicts whether a transaction is legitimate or fraudulent.”
