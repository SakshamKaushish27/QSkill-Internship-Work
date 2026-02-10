
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"F:\Coding\PYTHON\Qskill\report.csv") 
print(df.head())
print(df.info())
print(df.describe())
average_value = df["Marks"].mean()
print("Average marks:", average_value)
#bar graph
cat=df.groupby("Name")["Marks"].mean()
plt.figure()
cat.plot(kind="bar")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

#Scatter
plt.figure()
plt.scatter(df["Name"],df["Marks"])
plt.show()

#heatwave
correlation_matrix = df.corr()

plt.figure()
plt.imshow(correlation_matrix)
plt.colorbar()
plt.xticks(range(len(correlation_matrix.columns)), correlation_matrix.columns, rotation=90)
plt.yticks(range(len(correlation_matrix.columns)), correlation_matrix.columns)
plt.title("Correlation Heatmap")
plt.show()

