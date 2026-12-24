FROM python:3.12-slim

WORKDIR /app

COPY app.py test_app.py ./

CMD ["python", "-B", "app.py"]