from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Read links from input_links.txt
with open("input_links.txt", "r", encoding="utf-8") as f:
    links = [line.strip() for line in f if line.strip()]

resolved_links = []

# Setup Chrome in headless mode
options = webdriver.ChromeOptions()
options.add_argument("--headless")   # run without opening a window
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

for link in links:
    try:
        driver.get(link)
        time.sleep(2)  # wait for redirect
        resolved_links.append(driver.current_url)
    except Exception as e:
        resolved_links.append(f"Error: {e}")

driver.quit()

# Save results to file
with open("resolved_links.txt", "w", encoding="utf-8") as f:
    for l in resolved_links:
        f.write(l + "\n")

print("✅ Done! Resolved links saved to resolved_links.txt")
