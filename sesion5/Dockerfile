FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN python -m compileall -q sesion1 sesion2 sesion3 sesion4 sesion6 sesion11
CMD ["python", "-m", "unittest", "discover", "-s", "tests", "-v"]
