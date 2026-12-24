FROM python:3.12-slim

WORKDIR /app

COPY app.py test_app.py ./

ARG APP_VERSION=dev

ENV APP_VERSION=${APP_VERSION}
ENV BIND_HOST=0.0.0.0

CMD ["python", "-B", "app.py"]