from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.common.appiumby import AppiumBy
class AppPage:
    def __init__(self,driver): self.driver=driver; self.wait=WebDriverWait(driver,20)
    def by_id(self,x): return self.wait.until(EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID,x)))
    def tap(self,x): self.by_id(x).click()
    def type(self,x,text):
        e=self.by_id(x); e.clear(); e.send_keys(text)
    def visible(self,x): return self.by_id(x).is_displayed()
