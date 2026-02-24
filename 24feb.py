import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

data =pd.read_csv("train.csv")
# print(data.head())

# select the features : 

data =data[['Survived','Pclass','Sex','Age']]
data['Age'] =data['Age'].fillna(data['Age'].mean())

data['Sex'] = data['Sex'].map({'male':0,'female':1})
# print(data.isnull().sum())

X=data.drop('Survived',axis=1)
y=data['Survived']

# train : 

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model =KNeighborsClassifier(n_neighbors=5)
model.fit(X_train,y_train)

y_pred =model.predict(X_test)
print("accuracy score : ",accuracy_score(y_test,y_pred))
"""

example :3 using movies data set  : 

Goal (Example Classification Problem)

Let’s create a new target:

Predict whether a movie is Hit (1) or Flop (0)
based on revenue.

Rule:
If revenue > 500,000,000 → Hit (1)
Else → Flop (0)

hint select features  : ['budget', 'popularity', 'vote_average', 'vote_count']
"""