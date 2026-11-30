FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY model.joblib test.csv run_project.py ./

CMD ["python", "run_project.py"]
