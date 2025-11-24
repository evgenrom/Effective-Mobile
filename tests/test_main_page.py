import sys
import os
import pytest
import allure

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.pages.main_page import MainPage

@allure.feature('Footer navigation')
class TestFooterNavigation:
    @pytest.mark.parametrize('block, name, expected_text', [
        ('company', 'о нас', 'о нас'),
        ('company', 'вакансии', 'вакансии'),
        ('company', 'отзывы', 'отзывы'),
        ('company', 'контакты', 'контакты'),
        ('service', 'аутстафф', 'аутстафф'),
        ('service', 'трудоустройство', 'трудоустройство'),
        ('service', 'консультация', 'консультация'),
    ])
    def test_footer_navigation(self, page, block, name, expected_text):
        main = MainPage(page)
        main.open()
        with allure.step(f'Клик по футерному пункту "{name}" (блок {block})'):
            main.go_to_footer_link(name, block)
        with allure.step(f'Проверка, что контент "{expected_text}" виден на странице'):
            assert main.section_is_visible(expected_text), \
                f'После клика по "{name}" текст "{expected_text}" не найден на странице.'
