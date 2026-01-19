FROM python:3.13.10
WORKDIR / docker_power
COPY . .
CMD ["python","power.py"]