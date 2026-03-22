FROM python:3.9-slim
RUN apt-get update && apt-get install -y default-jdk
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8501 5000
CMD ["streamlit", "run", "src/app.py", "--server.address=0.0.0.0"]