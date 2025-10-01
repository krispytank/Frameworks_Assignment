import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

st.title("Data Analysis and Visualization App")
st.header("Task 1 Data loading and basic exploration")
st.write("Author: Brian Kiprono")

# Load and display a sample dataset
st.write("### Sample Dataset")  
data = pd.read_csv('metadata.csv')
pd.set_option('display.max_columns', None)  # display all columns
pd.set_option('display.max_rows', None)     # display all rows
st.write("Displaying the first 20 rows of the dataset:")    
st.dataframe(data.head()) 

# display data structure
st.write("### Data Structure")
rows, cols = data.shape
st.write(f"The dataset contains {rows} rows and {cols} columns.")

# Display basic statistics
st.write("### Basic Statistics")
st.write(data.describe())

# show data types of each column
st.write("### Data Types")
st.write(data.dtypes)

# check for missing values in the dataset
st.write("### Missing Values")
st.write(data.isnull().sum())

# show statistics of columns with numerical data types
st.write("### Numerical Data Statistics")
numerical_data = data.select_dtypes(include=['int64', 'float64'])
st.write(numerical_data.describe())

# data cleaning
st.header("Task 2 Data Cleaning")
st.write("### Handling Missing Values")

# Fill missing values with the mean of the column
data_cleaned = data.fillna(data.mean(numeric_only=True))
st.write("Missing values have been filled with the mean of their respective columns.")
st.write(data_cleaned.isnull().sum())   
st.write("Displaying the first 20 rows of the cleaned dataset:")    
st.dataframe(data_cleaned.head(20))

# convert publish_time column to datetime format
if 'publish_time' in data_cleaned.columns:
    data_cleaned['publish_time'] = pd.to_datetime(data_cleaned['publish_time'], errors='coerce')
    st.write("Converted 'publish_time' column to datetime format.")
    st.write(data_cleaned['publish_time'].head(20))
else:
    st.write("No 'publish_time' column found in the dataset.")

# Extract year from publish_time
if 'publish_time' in data_cleaned.columns:
    data_cleaned['publish_year'] = data_cleaned['publish_time'].dt.year
    st.write("Extracted 'publish_year' from 'publish_time'.")
    st.write(data_cleaned[['publish_time', 'publish_year']].head(20))
else:
    st.write("No 'publish_time' column found to extract year.")

#  Data Analysis and Visualization 
st.header("Task 3 Data Analysis and Visualization")
st.write("### Data Visualization")
year_counts = data_cleaned['publish_year'].value_counts().sort_index()
st.subheader("Number of Publications per Year")
st.dataframe(year_counts)

# Plotting the number of publications per year
plt.figure(figsize=(30, 15))
sns.barplot(x=year_counts.index, y=year_counts.values, palette='viridis')
plt.xlabel('Year')
plt.ylabel('Number of Publications')
plt.title('Number of Publications per Year')
plt.xticks(rotation=45)
st.pyplot(plt)  
plt.clf()  

# Top 10 journal publishing covid-19 reasearch
top_journals = data_cleaned['journal'].value_counts().nlargest(10)
st.subheader("Top 10 Journals Publishing COVID-19 Research")
st.dataframe(top_journals)
plt.figure(figsize=(10, 6))
sns.barplot(x=top_journals.index, y=top_journals.values, palette='magma')
plt.xlabel('Journal')
plt.ylabel('Number of Publications')
plt.title('Top 10 Journals Publishing COVID-19 Research')
plt.xticks(rotation=45)
st.pyplot(plt)  
plt.clf()


# find frequent values in title column
st.subheader("Most Frequent Words in Titles")
data_cleaned['title'] = data_cleaned['title'].astype(str)  # Ensure titles are strings
all_titles = ' '.join(data_cleaned['title']).lower()
title_words = pd.Series(all_titles.split()).value_counts().nlargest(10)
st.dataframe(title_words)
plt.figure(figsize=(10, 6))
sns.barplot(x=title_words.index, y=title_words.values, palette='coolwarm')
plt.xlabel('Words')
plt.ylabel('Frequency')
plt.title('Most Frequent Words in Titles')
plt.xticks(rotation=45)
st.pyplot(plt)  
plt.clf()
