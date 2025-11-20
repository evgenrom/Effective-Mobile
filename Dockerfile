FROM python:3.10
WORKDIR /app
COPY requirements.txt ./
RUN pip install --upgrade pip && pip install -r requirements.txt && playwright install --with-deps
COPY . .
CMD ["pytest", "--alluredir=allure-results"]
