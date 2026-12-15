# Spam_Email_Classifier
AI-Based Spam Email Classifier using Python, Flask and Machine Learning.
📌 About The Project

-The AI-Based Spam Email Classifier is a machine learning web application developed using Python and Flask.
-It analyzes text messages and predicts whether a message is Spam or Not Spam.
-The project uses the SMS Spam Collection dataset and a Naive Bayes machine learning algorithm to classify messages.

🎯 Project Objectives

-Identify spam and legitimate text messages.
-Apply machine learning for text classification.
-Convert text data into numerical features.
-Build a simple and user-friendly web application.
-Understand the practical implementation of machine learning.

✨ Key Features

-📝 Enter any text message for classification.
-🤖 Predict Spam or Not Spam.
-⚡ Fast prediction using a trained ML model.
-🎨 Simple and user-friendly interface.
-🌐 Flask-based web application.
-📊 Machine learning model trained using a dataset.

🛠️ Technologies Used

-Technology
-Purpose
-Python
-Main programming language
-Flask
-Web application framework
-Scikit-learn
-Machine learning
-Pandas
-Dataset handling
-CountVectorizer
-Text-to-number conversion
-Naive Bayes
-Classification algorithm
-HTML
   Web page structure
-CSS
   Website styling

🧠 Machine Learning Algorithm

1. CountVectorizer 
   -Converts text messages into numerical features so that the machine learning model can process them.

2. Multinomial Naive Bayes
   -A classification algorithm used to predict whether a text message is Spam or Not Spam.

⚙️ How It Works

-Load the SMS Spam Collection dataset.
-Separate messages and their labels.
-Convert text into numerical data using CountVectorizer.
-Split the dataset into training and testing data.
-Train the model using Multinomial Naive Bayes.
-Save the trained model using Pickle.
-Enter a message through the Flask web application.
-Display the classification result.

📂 Project Structure

Spam_Email_Classifier/
│
├── app.py
├── train_model.py
├── spam.csv
├── model.pkl
├── vectorizer.pkl
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css

🚀 Installation and Setup

Step 1: Clone the Repository

git clone https://github.com/akshatashendre018/Spam_Email_Classifier.git

Step 2: Open the Project Folder

cd Spam_Email_Classifier

Step 3: Install Required Libraries

pip install flask pandas scikit-learn

Step 4: Train the Machine Learning Model

python train_model.py

Step 5: Run the Flask Application

python app.py

Step 6: Open in Browser

http://127.0.0.1:5000

📸 Application Preview

Add a screenshot of your working project here.

![Spam Classifier Screenshot]E:\Spam_Email_Classifier\Screenshot 2026-12-15 200325.png

📈 Model Evaluation

The model is evaluated using a train-test split.

The training script displays the model's accuracy on the test dataset.

🔮 Future Enhancements

-Use a larger and more diverse email dataset.
-Improve classification performance.
-Add email file upload functionality.
-Develop a more attractive user interface.
-Explore additional machine learning algorithms.

👩‍💻 Developer

-Akshata Shendre
-B.Tech – Artificial Intelligence
-Priyadarshini Bhagwati College of Engineering, Nagpur
-GitHub: akshatashendre018

⭐ If you find this project interesting, consider giving this repository a star!
