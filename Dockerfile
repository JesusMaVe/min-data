FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ src/
COPY data/ data/
COPY BD_Proyecto/ BD_Proyecto/

CMD ["python", "src/01_load_data.py"]
