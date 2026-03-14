FROM python:3.11-slim

WORKDIR /app

# 1. Clean any pre-existing google folders that might cause conflicts
RUN rm -rf /usr/local/lib/python3.11/site-packages/google

# 2. Copy and install
COPY requirements.txt .
RUN pip install --no-cache-dir -U pip
RUN pip install --no-cache-dir google-genai python-dotenv

# 3. Copy the rest of the code
COPY . .

CMD ["tail", "-f", "/dev/null"]