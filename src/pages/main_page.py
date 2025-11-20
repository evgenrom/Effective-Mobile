from playwright.sync_api import Page, expect

class MainPage:
    URL = "https://www.effective-mobile.ru/"
    ABOUT_LINK = "text=О нас"
    CONTACTS_LINK = "text=Контакты"
    VACANCIES_LINK = "text=Вакансии"
    REVIEWS_LINK = "text=Отзывы"
    OUTSTAFF_LINK = "text=Аутстафф"
    EMPLOYMENT_LINK = "text=Трудоустройство"
    CONSULTATION_LINK = "text=Консультация"

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(self.URL)

    def go_to_about(self):
        self.page.click(self.ABOUT_LINK)

    def go_to_contacts(self):
        self.page.click(self.CONTACTS_LINK)

    def go_to_vacancies(self):
        self.page.click(self.VACANCIES_LINK)

    def go_to_reviews(self):
        self.page.click(self.REVIEWS_LINK)

    def go_to_outstaff(self):
        self.page.click(self.OUTSTAFF_LINK)

    def go_to_employment(self):
        self.page.click(self.EMPLOYMENT_LINK)

    def go_to_consultation(self):
        self.page.click(self.CONSULTATION_LINK)

    def go_to_footer_company(self, name: str):
        self.page.click(f'footer >> text={name}')
    
    def go_to_footer_service(self, name: str):
        self.page.click(f'footer >> text={name}')
    
    def section_is_visible(self, visible_text: str) -> bool:
        return self.page.is_visible(f'text="{visible_text}"')
