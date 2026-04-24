# Python base image
FROM python:3.12-slim

# work directory
WORKDIR /app

# system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev

# copy requirements
COPY requirements.txt .

# install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# copy project
COPY . .

# port
EXPOSE 8000

# run server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]