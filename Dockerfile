FROM python:3.12-slim

WORKDIR /app

COPY app.py test_app.py ./

ARG APP_VERSION=dev

RUN printf '%s\n' "$APP_VERSION" > /app/VERSION

ENV BIND_HOST=0.0.0.0

CMD ["python", "-B", "app.py"]