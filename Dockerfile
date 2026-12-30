FROM  amazonlinux

WORKDIR /app

COPY . /app

RUN dnf update -y && \
    dnf install -y python3 python3-pip && \
    pip3 -r requirements.txt
CMD ["python3","app.py"]



