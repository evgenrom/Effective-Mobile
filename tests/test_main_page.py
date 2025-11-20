import sys
import os
import pytest
import allure

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.pages.main_page import MainPage

@allure.feature('Footer navigation')
@pytest.mark.parametrize('block, name, expected_text', [
    ('Компания', 'О нас', 'О нас'),
    ('Компания', 'Вакансии', 'Вакансии'),
    ('Компания', 'Отзывы', 'Отзывы'),
    ('Компания', 'Контакты', 'Контакты'),
    ('Услуги', 'Аутстафф', 'Аутстафф'),
    ('Услуги', 'Трудоустройство', 'Трудоустройство'),
    ('Услуги', 'Консультация', 'Консультация'),
])
def test_footer_navigation(page, block, name, expected_text):
    main = MainPage(page)
    main.open()
    with allure.step(f'Клик по футерному пункту "{name}" (блок {block})'):
        if block == 'Компания':
            main.go_to_footer_company(name)
        else:
            main.go_to_footer_service(name)
    with allure.step(f'Проверка, что контент "{expected_text}" виден на странице'):
        assert main.section_is_visible(expected_text), f'После клика по "{name}" текст "{expected_text}" не найден на странице.'
