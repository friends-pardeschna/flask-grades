# אתר גיליון ציונים - Flask

אתר Flask המציג רשימת ציונים של תלמידים. **המידע נטען דינמית** מקובץ `data/students.json`
חיצוני - כלומר אפשר לעדכן את קובץ ה-JSON והאתר יציג את הנתונים המעודכנים בלי לשנות קוד.

## מבנה הפרויקט

```
flask-grades/
├── app.py                 # אפליקציית Flask
├── data/
│   └── students.json      # מקור המידע הדינמי (הופק מקובץ האקסל)
├── templates/
│   ├── base.html
│   ├── index.html          # טבלת כל התלמידים
│   ├── student.html         # דף פרטי תלמיד
│   └── 404.html
├── static/
│   └── style.css
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── .gitignore
```

## הרצה מקומית (ללא Docker)

```bash
pip install -r requirements.txt
python app.py
```
האתר יעלה בכתובת http://localhost:5000

## הרצה עם Docker

```bash
docker build -t flask-grades .
docker run -p 5000:5000 flask-grades
```
האתר יעלה בכתובת http://localhost:5000

## נתיבים (Routes)

| נתיב | תיאור |
|------|-------|
| `/` | טבלת כל התלמידים + ממוצע כיתתי |
| `/student/<tz>` | דף פרטי לתלמיד לפי תעודת זהות |

## עדכון הנתונים

כדי לעדכן את הנתונים, פשוט ערכו את `data/students.json` - אין צורך לגעת בקוד.
