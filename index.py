import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from word2number import w2n

df = pd.read_csv("./hire.csv")

df['experience'] = df['experience'].apply(w2n.word_to_num)

X = df[['test_score(out of 10)', 'interview_score(out of 10)', 'experience']]
y = df['salary($)']

reg = LinearRegression()
reg.fit(X, y)

print("\nModel trained successfully\n")

test_score = float(input("Enter test score (out of 10): "))
interview_score = float(input("Enter interview score (out of 10): "))
experience = int(input("Enter experience (years): "))

prediction = reg.predict([[test_score, interview_score, experience]])

print("\nPredicted Salary:", prediction[0])

plt.scatter(df['experience'], y)
plt.xlabel("Experience (years)")
plt.ylabel("Salary ($)")
plt.title("Experience vs Salary")
plt.show()
