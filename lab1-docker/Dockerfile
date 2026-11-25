FROM python:3.12-slim

WORKDIR /app

# сначала зависимости, чтобы слой кешировался и не ставился заново при каждой правке кода
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# не запускаем от root
RUN useradd -m appuser
USER appuser

EXPOSE 8000

CMD ["gunicorn", "-b", "0.0.0.0:8000", "--threads", "4", "app:app"]
