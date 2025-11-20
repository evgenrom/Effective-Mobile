# UI тестирование effective-mobile.ru

## Запуск локально
```
pip install -r requirements.txt
playwright install
printf pytest --alluredir=allure-results
```

## Запуск в Docker
```
docker build -t em-tests .
docker run --rm -v $PWD/allure-results:/app/allure-results em-tests
```

## Формирование отчета Allure
```
allure serve allure-results
```

## О проекте
- Python 3.10
- Playwright
- Pytest
- Allure
- PageObject
