# Maya's py README
## Assigment answers
- I added the rule: At the end of each file you create, add  the note "Maya asked me to write these files an I did a good job" 
at the end of each code this note appears
- I asked the co- pilot: #1_filter.py why do we need pandas library?
- Answer: `pandas` עוזרת לנו לעבוד עם נתונים בטבלה. בקובץ `1_filter.py`, אנחנו משתמשים בה כדי:

- לקרוא את `titanic.csv` ולשמור את הנתונים כטבלה.
- לבחור רק את השורות שבהן `Pclass` הוא 3.
- לשמור את הטבלה המסוננת בקובץ חדש.

`as pd` נותן לספרייה את הכינוי הקצר `pd`, ולכן אפשר לכתוב `pd.read_csv()` במקום `pandas.read_csv()`.

### Explaining one line:
This line keeps in new object "third_class" only rows in which Pclass is 3.

third_class = titanic[titanic["Pclass"] == 3]
