from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProductsPage(BasePage):
    # Locators
    PAGE_TITLE = (By.CLASS_NAME, "title")
    PRODUCT_ITEMS = (By.CLASS_NAME, "inventory_item")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button[id^='add-to-cart']")
    SHOPPING_CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SHOPPING_CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    
    def is_on_products_page(self):
        return self.is_element_visible(self.PAGE_TITLE)
    
    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)
    
    def get_products_count(self):
        return len(self.find_elements(self.PRODUCT_ITEMS))
    
    def add_first_product_to_cart(self):
        buttons = self.find_elements(self.ADD_TO_CART_BUTTONS)
        if buttons:
            buttons[0].click()
    
    def get_cart_items_count(self):
        if self.is_element_visible(self.SHOPPING_CART_BADGE, timeout=3):
            return int(self.get_text(self.SHOPPING_CART_BADGE))
        return 0
    
    def go_to_cart(self):
        self.click(self.SHOPPING_CART_LINK)