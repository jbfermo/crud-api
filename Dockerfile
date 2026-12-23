FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py repository.py supabase_client.py auth.py gates.py guard.py ./
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "3000"]
