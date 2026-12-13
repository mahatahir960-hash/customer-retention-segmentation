FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir pandas numpy scikit-learn
COPY . .
CMD ["python", "scripts/run_analysis.py"]
