from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 1. Open Chrome browser
driver = webdriver.Chrome()

# 2. Open the Google Form
driver.get("https://docs.google.com/forms/d/e/1FAIpQLSdUCd3UWQ3VOgeg0ZzNeT-xzNawU8AJ7Xidml-w1vhfBcvBWQ/viewform?fbzx=-7006514860683505774")
driver.maximize_window()
time.sleep(3)  # Wait for the page to load

# 3. Fill in Full Name
name_box = driver.find_element(By.XPATH, "//input[@aria-labelledby='i1 i4']")
name_box.send_keys("V Tushar Kumar")

# 4. Fill in Contact Number
contact_box = driver.find_element(By.XPATH, "//input[@aria-labelledby='i6 i9']")
contact_box.send_keys("8435913975")

# 5. Fill in Email ID
email_box = driver.find_element(By.XPATH, "//input[@aria-labelledby='i11 i14']")
email_box.send_keys("vtusharkumar2@gmail.com")

# 6. Fill in Full Address
address_box = driver.find_element(By.CLASS_NAME, "KHxj8b")
address_box.send_keys("12/7 Htype Khamaria Jabalpur MP")

# 7. Fill in Pin Code
pincode_box = driver.find_element(By.XPATH, "//input[@aria-labelledby='i21 i24']")
pincode_box.send_keys("482005")

# 8. Fill in Date of Birth (YYYY-MM-DD)
dob_box = driver.find_element(By.XPATH, "//input[@type='date']")
dob_box.send_keys("2001-08-10")

# 9. Fill in Gender
gender_box = driver.find_element(By.XPATH, "//input[@aria-labelledby='i32 i35']")
gender_box.send_keys("Male")

# 10. Fill in Captcha/Code
captcha_box = driver.find_element(By.XPATH, "//input[@aria-labelledby='i37 i40']")
captcha_box.send_keys("GNFPYC")

# 11. Click Submit button
submit_btn = driver.find_element(By.XPATH, "//span[text()='Submit']/ancestor::div[@role='button']")
submit_btn.click()

# 12. Wait a bit to make sure submission goes through
time.sleep(3)

# 13. Take screenshot of confirmation
driver.save_screenshot("confirmation.png")

# 14. Close the browser
driver.quit()

print("Form submitted successfully! Screenshot saved as confirmation.png")