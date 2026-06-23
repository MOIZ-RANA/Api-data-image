FROM python:3.12-slim

WORKDIR /app

RUN pip install requests pandas

COPY Api-image.py .

CMD ["python", "Api-image.py"]