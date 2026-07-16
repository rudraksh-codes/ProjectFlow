#Base Image 
FROM python:3.12.4-slim

#Build Argument
ARG APP_VERSION=1.0.0 

#Environment Variables 
ENV PYTHONDONWRITERBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV APP_VERSION=${APP_VERSION}

#working directory
WORKDIR /app

#copy dependency file first
COPY requirements.txt .

#Install dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

#copy application
COPY . .

#expose fastapi port
EXPOSE 8000

#Default executable
ENTRYPOINT ["uvicorn"]

#Default arguments
CMD ["app.main:app", "--host", "0.0.0.0", "--port", "8000"]
