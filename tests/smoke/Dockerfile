FROM python:3.12-slim

WORKDIR /workspace

COPY tests/smoke ./tests/smoke
COPY k8s/components/hook-scripts ./k8s/components/hook-scripts

CMD ["python", "tests/smoke/smoke.py"]
