FROM python:3.9

WORKDIR /app

COPY . .

# Upgrade pip first (IMPORTANT)
RUN pip install --upgrade pip

# Install packages without cache (VERY IMPORTANT FIX)
RUN pip install --no-cache-dir pandas pyarrow faker pyyaml ray pytest

CMD ["python", "src/main.py"]