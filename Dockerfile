FROM python:3.12-slim

WORKDIR /app

COPY app.py test_app.py ./

ENV BIND_HOST=0.0.0.0

CMD ["python", "-B", "app.py"]