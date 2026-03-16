**market for onions:**                 

**----------------------**          

&nbsp;Here are the \*\*market names in alphabetical order\*\* from your \*\*`onion.csv`\*\* file:



1\. Adilabad (Rythu Bazar)

2\. Asifabad

3\. Bowenpally

4\. Devarakadra

5\. Erragadda (Rythu Bazar)

6\. Gudimalkapur

7\. Hanmarkonda (Rythu Bazar)

8\. Jainath

9\. Kurnool

10\. L B Nagar

11\. Mahabubnagar (Rythu Bazar)

12\. Mahboob Manison

13\. Miryalguda (Rythu Bazar)

14\. Nizamabad

15\. Pattikonda

16\. Sadasivpet

17\. Siddipet (Rythu Bazar)







**market for potatos:** 

**----------------------**

**Here’s the list of markets found in your \*\*`potato.csv`\*\* file:**



**1. Venkateswarnagar**

**2. Mahboob Manison**

**3. Mahabubnagar (Rythu Bazar)**

**4. L B Nagar**

**5. Hanmarkonda (Rythu Bazar)**

**6. Erragadda (Rythu Bazar)**

**7. Bowenpally**

**8. Siddipet (Rythu Bazar)**

**9. Warangal**

**10. Kalwakurthy**

**11. Vantamamidi**

**12. Miryalguda (Rythu Bazar)**

**13. Gudimalkapur**

**14. Jainath**

**15. Adilabad (Rythu Bazar)**

**16. Karimnagar (Rythu Bazar)**

    



**```python?code\_reference\&code\_event\_index=2**

**import pandas as pd**



**# Load the dataframe**

**df = pd.read\_csv('tomato.csv')**



**# Display the first few rows and column information**

**print(df.head().to\_markdown(index=False, numalign="left", stralign="left"))**

**print(df.info())**



**```**



**```text?code\_stdout\&code\_event\_index=2**

**| STATE          | District Name   | Market Name             | Commodity   | Modal\_Price   | Price\_Date   |**

**|:---------------|:----------------|:------------------------|:------------|:--------------|:-------------|**

**| Andhra Pradesh | kurnool         | Pattikonda              | Tomato      | 2500          | 6/6/2023     |**

**| Andhra Pradesh | nalgonda        | Miryalguda(Rythu Bazar) | Tomato      | 4000          | 6/6/2023     |**

**| Andhra Pradesh | karimnagar      | Karimnagar(Rythu Bazar) | Tomato      | 4200          | 6/6/2023     |**

**| Andhra Pradesh | mahbubnagar     | Shadnagar               | Tomato      | 2500          | 6/6/2023     |**

**| Andhra Pradesh | nalgonda        | Venkateswarnagar        | Tomato      | 2000          | 6/6/2023     |**

**<class 'pandas.core.frame.DataFrame'>**

**RangeIndex: 562 entries, 0 to 561**

**Data columns (total 6 columns):**

 **#   Column         Non-Null Count  Dtype** 

**---  ------         --------------  -----** 

 **0   STATE          562 non-null    object**

 **1   District Name  562 non-null    object**

 **2   Market Name    562 non-null    object**

 **3   Commodity      562 non-null    object**

 **4   Modal\_Price    562 non-null    int64** 

 **5   Price\_Date     562 non-null    object**

**dtypes: int64(1), object(5)**

**memory usage: 26.5+ KB**

**None**



**```**



**```python?code\_reference\&code\_event\_index=5**

**# Get unique market names, sort them alphabetically, and convert to a list**

**market\_list = sorted(df\['Market Name'].unique().tolist())**



**# Print the list of markets**

**print("List of Markets (Alphabetical Order):")**

**for market in market\_list:**

    **print(market)**



**```**



**```text?code\_stdout\&code\_event\_index=5**

**List of Markets (Alphabetical Order):**

**Adilabad(Rythu Bazar)**

**Bowenpally**

**Erragadda(Rythu Bazar)**

**Gajwel**

**Gudimalkapur**

**Hanmarkonda(Rythu Bazar)**

**Jainath**

**Kalwakurthy**

**Karimnagar**

**Karimnagar(Rythu Bazar)**

**L B Nagar**

**Mahabubnagar(Rythu Bazar)**

**Mahboob Manison**

**Mancharial**

**Miryalguda(Rythu Bazar)**

**Pattikonda**

**Sangareddy**

**Shadnagar**

**Vantamamidi**

**Venkateswarnagar**

**Warangal**



**```**

**markets for tomatos:**

**--------------------------**

**The list of markets from the dataset in alphabetical order is:**



**1.  Adilabad(Rythu Bazar)**

**2.  Bowenpally**

**3.  Erragadda(Rythu Bazar)**

**4.  Gajwel**

**5.  Gudimalkapur**

**6.  Hanmarkonda(Rythu Bazar)**

**7.  Jainath**

**8.  Kalwakurthy**

**9.  Karimnagar**

**10. Karimnagar(Rythu Bazar)**

**11. L B Nagar**

**12. Mahabubnagar(Rythu Bazar)**

**13. Mahboob Manison**

**14. Mancharial**

**15. Miryalguda(Rythu Bazar)**

**16. Pattikonda**

**17. Sangareddy**

**18. Shadnagar**

**19. Vantamamidi**

**20. Venkateswarnagar**

**21. Warangal**







**market for rice:**

**--------------------**

**Tiruvuru**







**market for wheat:**

**-------------------**

**The list of markets from the `wheat.csv` dataset in alphabetical order is:**



**1.  \*\*Bhainsa\*\***

**2.  \*\*Sadasivpet\*\***

**3.  \*\*Zaheerabad\*\***



