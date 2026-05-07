import pandas as pd
import matplotlib.pyplot as plt 

df= pd.read_csv ('data/data.csv')
#bar chart
plt.figure(figsize=(8,4))
plt.bar(df['name'], df['math'], color='purple', alpha=0.8)
plt.xlabel("student name")
plt.ylabel("math sorce")
plt.title('math score of Each student')
plt.tight_layout ()
plt.savefig('output/bar-Chart.png')
plt.show()