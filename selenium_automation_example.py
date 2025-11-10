# EXAMPLE: Using Selenium for page automation
# (You'd need to: pip install selenium)

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def automate_website():
    """Example of automating interactions on Noah's portfolio"""
    
    # Setup Chrome driver
    driver = webdriver.Chrome()
    
    try:
        # Navigate to the site
        print("🌐 Opening website...")
        driver.get("https://noahfeller.com/")
        time.sleep(2)
        
        # Find and click on "Social Media Histories" project
        print("🔍 Finding 'Social Media Histories' link...")
        
        # Method 1: Using CSS selector
        smh_link = driver.find_element(By.CSS_SELECTOR, 'a[href="./social-media-histories"]')
        
        # Or Method 2: Using XPath with text
        # smh_link = driver.find_element(By.XPATH, '//a[.//h6[contains(text(), "Social Media Histories")]]')
        
        # Or Method 3: Using class name (less reliable)
        # smh_link = driver.find_element(By.CLASS_NAME, 'framer-bhrw5z')
        
        print(f"✓ Found link: {smh_link.text[:50]}")
        
        # Click the link
        print("👆 Clicking on Social Media Histories...")
        smh_link.click()
        time.sleep(2)
        
        # Wait for page to load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "h1"))
        )
        
        # Get the new page title
        print(f"📄 New page title: {driver.title}")
        
        # Extract content from the project page
        print("\n📊 Extracting project content...")
        headings = driver.find_elements(By.CSS_SELECTOR, 'h1, h2, h3')
        for heading in headings[:5]:
            print(f"   • {heading.text}")
        
        # Take a screenshot
        driver.save_screenshot("social_media_histories.png")
        print("📸 Screenshot saved!")
        
        # Go back to homepage
        print("\n⬅️ Navigating back...")
        driver.back()
        time.sleep(2)
        
        # Find all project cards
        print("\n🗂️ Finding all projects...")
        project_cards = driver.find_elements(By.CSS_SELECTOR, 'a.framer-nhNYg')
        print(f"   Found {len(project_cards)} projects:")
        
        for card in project_cards:
            title = card.find_element(By.TAG_NAME, 'h6').text
            print(f"      • {title}")
        
    finally:
        # Close browser
        print("\n✅ Closing browser...")
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    # Note: This requires selenium and chromedriver installed
    # pip install selenium
    # You also need Chrome browser installed
    print("⚠️  This is an example script. Uncomment to run:")
    print("⚠️  Make sure you have: pip install selenium")
    automate_website()
