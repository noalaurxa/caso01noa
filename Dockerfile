FROM python:3.11-slim

RUN apt-get update && apt-get install -y ffmpeg

WORKDIR /app

COPY requirements.txt .

# He añadido --no-cache-dir y --upgrade para evitar versiones viejas
RUN pip install --no-cache-dir --upgrade -r requirements.txt

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]
