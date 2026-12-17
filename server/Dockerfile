FROM python:3.12-slim

RUN useradd -m runner

WORKDIR /app

COPY application.py index.html ./

USER runner

EXPOSE 8000

CMD ["python3", "-u", "application.py"]
