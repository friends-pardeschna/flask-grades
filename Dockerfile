# שלב בסיס - תמונת פייתון קלה
FROM python:3.12-slim

# תיקיית עבודה בתוך הקונטיינר
WORKDIR /app

# העתקת קובץ הדרישות והתקנתן קודם (מנצל cache של Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# העתקת שאר קבצי הפרויקט
COPY . .

# הפורט שהאתר יאזין אליו
EXPOSE 5000

# הרצת האתר עם gunicorn (שרת production)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
