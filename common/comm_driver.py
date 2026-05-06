from playwright.sync_api import sync_playwright
from configs.configs import Configs

def get_page(browsertype=Configs.BROWSER_TYPE):
    pw=sync_playwright().start()
    if browsertype =='chrome':
        browser = pw.chromium.launch(headless=False,args=['--start-maximized'])
        page = browser.new_page(no_viewport=True)
        return page
    elif browsertype =='firefox':
        browser = pw.firefox.launch(headless=False)
        page = browser.new_page(viewport={'width':1920,'height':1080})
        return page

page=get_page()


