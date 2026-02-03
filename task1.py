#a intro or a basic tasks. like importing the datasets, printing the top 5 rows. 
#And the means for numerical columns. and top frequent data from Categorical columns.

#I will make it pretty later

import seaborn as sns
df=sns.load_dataset("titanic")
# print(df.head()) #THE TOP 5 ROWS printing..
# print(df.describe()) #shows all the numerical's mean, max, min,std
# print(df.info()) #give column informatiom like non-null count and datatype of columns.
# print(df.dtypes) #prints only the datatypes of columns
# print(df.count()) #shows non-null entries in each columns
# print(len(df))
# print(df.shape[1])