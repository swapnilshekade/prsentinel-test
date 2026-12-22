FROM python:latest
USER root
WORKDIR /app
COPY . /app
RUN curl -sSL https://get.example.com/install.sh | sh
RUN pip install -r requirements.txt
ENV ADMIN_PASSWORD=Sup3rS3cretAdm1n!
EXPOSE 5000 22
CMD ["python", "-m", "app.api"]
