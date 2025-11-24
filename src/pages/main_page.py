from playwright.sync_api import Page

class MainPage:
    URL = "https://www.effective-mobile.ru/"

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(self.URL)

    def go_to_footer_link(self, name: str, block: str):
        block_selector = f'footer [data-testid="footer-{block.lower()}"]'
        link_selector = f'{block_selector} [data-testid="footer-link-{name.lower()}"]'
        self.page.click(link_selector)

    def section_is_visible(self, visible_text: str) -> bool:
        # Более стабильный локатор: ищет именно секцию по data-testid
        return self.page.is_visible(f'[data-testid="section-{visible_text.lower()}"]')
