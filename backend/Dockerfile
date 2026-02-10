FROM python:3.13-slim

ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN adduser --disabled-password --gecos "Backend Service User" backend

COPY app.py .

RUN chown -R backend:backend /app

USER backend

EXPOSE 8080

CMD ["python3", "app.py"]
