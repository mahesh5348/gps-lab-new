FROM python:3.10

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY location_service.py .

EXPOSE 5000

CMD ["python","location_service.py"]
