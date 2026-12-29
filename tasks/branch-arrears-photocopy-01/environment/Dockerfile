# Agent runtime image: Python plus common image and data libraries.
FROM python:3.11-slim
RUN pip install --no-cache-dir pandas==2.2.* numpy==1.26.* scipy pillow matplotlib
COPY data/ /home/agent/data/
WORKDIR /home/agent
RUN mkdir -p /home/agent/results
