FROM python:3.9-slim
WORKDIR /app
RUN pip install flask textblob
RUN python -m textblob.download_corpora
COPY app.py .
EXPOSE 80
CMD ["python", "app.py"]
