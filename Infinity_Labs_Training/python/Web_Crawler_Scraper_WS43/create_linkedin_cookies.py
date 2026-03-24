import pickle
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.linkedin.com/login")

input("Log in to LinkedIn, Press enter to continue...")

pickle.dump(driver.get_cookies(), open("linkedin_cookies.pkl", "wb"))
driver.quit()
