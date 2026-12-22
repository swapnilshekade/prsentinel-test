FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
RUN useradd --create-home inventory
USER inventory
EXPOSE 5000
CMD ["python", "-m", "app.api"]
