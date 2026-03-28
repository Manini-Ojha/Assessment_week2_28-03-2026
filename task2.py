from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from time import sleep

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver = webdriver.Chrome(options=opts)

driver.get('https://www.vogue.in/')
driver.maximize_window()

shopping=driver.find_element(By.XPATH,'//a[text()="Shopping"]')
shopping.click()

parent_window=driver.current_window_handle

product=driver.find_element(By.XPATH,'//img[@alt="Image may contain Accessories Adult Person and Headband"]')
driver.execute_script("arguments[0].scrollIntoView();", product)
sleep(5)

product.click()
sleep(5)

all_windows=driver.window_handles
driver.switch_to.window(all_windows[-1])
sleep(2)

name=driver.find_element(By.TAG_NAME,'h1')
price=driver.find_element(By.XPATH,'(//div[@class="product-price fs-xl pt-0 pb-3"]/descendant::span[@class="money buckscc-money"])[1]')
print(f'{name.text}:{price.text}')

