# Use official Python runtime as a parent image
FROM python:3.10-slim

# Set the working directory in the container
WORKDIR /code

# Copy the requirements file into the container at /code
COPY ./requirements.txt /code/requirements.txt

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copy the current directory contents into the container at /code
COPY ./app /code/app
COPY ./static /code/static
COPY ./.env /code/.env 
# Note: Copying .env is risky for production images shared publicly, 
# but for personal deployment/private repo it's often done for simplicity. 
# Ideally, use environment variables in the deployment platform.

# Expose port 8000
EXPOSE 8000

# Run uvicorn when the container launches
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
