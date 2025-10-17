import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

#loading the dataset
iris = load_iris()
df = pd.DataFrame(iris.data,columns=iris.feature_names)
df['target'] = iris.target
df['flower_names'] = df['target'].apply(lambda x: iris.target_names[x])
#print(df.head())

#visualizing the dataset
sns.pairplot(df, hue='flower_names')
plt.suptitle('iris flower data visualization', y=0.2)
#plt.show()

#spliting the dataset
x = df[iris.feature_names]
y = df['target']
x_train , x_test,y_train, y_test = train_test_split(x,y, test_size=0.2, random_state=42) 

#training the model
model = RandomForestClassifier()
model.fit(x_train,y_train)

#evaluating the model using test data
y_pred = model.predict(x_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification report:\n",classification_report(y_test,y_pred))
print("Confusion matrix:\n", confusion_matrix(y_test,y_pred))

#evaluating the model using custom input
sample = np.array([[6.7,3.0,5.2,2.3]])
prediction = model.predict(sample)
print('Predicted flower species:', iris.target_names[prediction[0]])