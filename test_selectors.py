from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

def test_static_selectors():
    """Test selectors on the static HTML file first"""
    
    print("=" * 70)
    print("📄 TESTING SELECTORS ON STATIC HTML (page_export.html)")
    print("=" * 70)
    
    try:
        with open('page_export.html', 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')
    except FileNotFoundError:
        print("❌ page_export.html not found!")
        return
    
    # Test 1: By href attribute
    print("\n1️⃣  By href attribute: a[href='./social-media-histories']")
    result = soup.select('a[href="./social-media-histories"]')
    print(f"   Found: {len(result)} elements")
    if result:
        text = result[0].get_text(strip=True)[:80]
        print(f"   Text: {text}")
        print(f"   ✅ RELIABLE - href is unique")
    
    # Test 2: By class name
    print("\n2️⃣  By class name: .framer-bhrw5z")
    result = soup.select('.framer-bhrw5z')
    print(f"   Found: {len(result)} elements")
    if result:
        print(f"   ⚠️  WARNING - Found multiple! Class might not be unique")
    
    # Test 3: By text content in h6
    print("\n3️⃣  By text content: h6 containing 'Social Media Histories'")
    headings = soup.find_all('h6')
    matches = [h for h in headings if 'Social Media Histories' in h.text]
    print(f"   Found: {len(matches)} elements")
    if matches:
        parent = matches[0].find_parent('a')
        if parent:
            print(f"   Parent link: {parent.get('href')}")
        print(f"   ✅ RELIABLE - Text content is specific")
    
    # Test 4: Complex CSS selector
    print("\n4️⃣  Complex selector: a[href*='social-media'] h6")
    result = soup.select('a[href*="social-media"] h6')
    print(f"   Found: {len(result)} elements")
    if result:
        print(f"   Text: {result[0].text.strip()}")
        print(f"   ✅ GOOD - Combines href pattern with structure")
    
    # Test 5: Find all project cards
    print("\n5️⃣  Finding all project cards:")
    # Look for h6 tags with the specific style preset
    project_titles = soup.select('h6.framer-styles-preset-1psizml')
    print(f"   Found: {len(project_titles)} projects")
    for i, title in enumerate(project_titles[:5], 1):
        print(f"   {i}. {title.text.strip()}")
    
    # Test 6: Find links to all project pages
    print("\n6️⃣  All project page links:")
    project_links = soup.select('a[href^="./"]')
    print(f"   Found: {len(project_links)} internal links")
    unique_hrefs = set()
    for link in project_links[:10]:
        href = link.get('href')
        if href and href not in unique_hrefs and href not in ['./', './about']:
            unique_hrefs.add(href)
            print(f"   • {href}")

def test_live_selectors():
    """Test selectors on the live website with Selenium"""
    
    print("\n\n" + "=" * 70)
    print("🌐 TESTING SELECTORS ON LIVE WEBSITE (https://noahfeller.com/)")
    print("=" * 70)
    print("\n⏳ Opening Chrome browser...\n")
    
    # Setup Chrome options
    options = Options()
    # Uncomment next line to run headless (no visible browser)
    # options.add_argument('--headless')
    
    driver = webdriver.Chrome(options=options)
    
    try:
        # Navigate to site
        driver.get("https://noahfeller.com/")
        time.sleep(3)  # Wait for page to load
        
        print("✅ Page loaded successfully\n")
        
        # Define selectors to test
        selectors_to_test = [
            ("CSS: href attribute", 
             By.CSS_SELECTOR, 
             'a[href="./social-media-histories"]',
             "Most reliable - uses unique href"),
            
            ("CSS: class name", 
             By.CLASS_NAME, 
             'framer-bhrw5z',
             "Less reliable - might not be unique"),
            
            ("XPATH: by text in h6", 
             By.XPATH, 
             '//h6[contains(text(), "Social Media Histories")]',
             "Good - uses visible text content"),
            
            ("XPATH: by href pattern", 
             By.XPATH, 
             '//a[contains(@href, "social-media")]',
             "Good - uses href pattern"),
            
            ("CSS: nested selector", 
             By.CSS_SELECTOR, 
             'a[href*="social-media"] h6',
             "Good - combines multiple conditions"),
            
            ("CSS: data attribute", 
             By.CSS_SELECTOR, 
             'a[data-framer-name="SMH Card"]',
             "Depends on framework - might be very reliable"),
        ]
        
        for i, (name, method, selector, note) in enumerate(selectors_to_test, 1):
            try:
                element = driver.find_element(method, selector)
                text = element.text.strip()[:60]
                print(f"✅ Test {i}: {name}")
                print(f"   Selector: {selector}")
                print(f"   Found: '{text}'")
                print(f"   Note: {note}")
            except Exception as e:
                print(f"❌ Test {i}: {name}")
                print(f"   Selector: {selector}")
                print(f"   Error: {str(e)[:100]}")
                print(f"   Note: {note}")
            print()
        
        # Test clicking the element
        print("-" * 70)
        print("\n🖱️  TESTING CLICK INTERACTION\n")
        
        try:
            # Use the most reliable selector
            element = driver.find_element(By.CSS_SELECTOR, 'a[href="./social-media-histories"]')
            print(f"✅ Found element: {element.text[:50]}")
            
            # Click it
            print("⏳ Clicking 'Social Media Histories' link...")
            element.click()
            time.sleep(3)
            
            # Check if navigation worked
            current_url = driver.current_url
            print(f"✅ Navigation successful!")
            print(f"   New URL: {current_url}")
            print(f"   Page title: {driver.title}")
            
            # Go back
            print("\n⏳ Navigating back to homepage...")
            driver.back()
            time.sleep(2)
            print(f"✅ Back at: {driver.current_url}")
            
        except Exception as e:
            print(f"❌ Click test failed: {e}")
        
        # Test finding multiple elements
        print("\n" + "-" * 70)
        print("\n🔍 FINDING ALL PROJECT CARDS\n")
        
        try:
            # Find all project links
            cards = driver.find_elements(By.CSS_SELECTOR, 'a.framer-nhNYg')
            print(f"✅ Found {len(cards)} project cards:")
            
            for i, card in enumerate(cards, 1):
                try:
                    title = card.find_element(By.TAG_NAME, 'h6').text
                    href = card.get_attribute('href')
                    print(f"   {i}. {title}")
                    print(f"      URL: {href}")
                except:
                    pass
            
        except Exception as e:
            print(f"❌ Failed to find cards: {e}")
        
    finally:
        print("\n" + "=" * 70)
        print("🏁 Tests complete! Closing browser in 3 seconds...")
        print("=" * 70)
        time.sleep(3)
        driver.quit()

def main():
    """Run all selector tests"""
    
    print("\n")
    print("🔬 SELECTOR TESTING SUITE")
    print("This will test different ways to find elements on a webpage")
    print()
    
    # First test on static HTML (fast, no browser needed)
    test_static_selectors()
    
    # Then test on live site with Selenium (slower, needs Chrome)
    print("\n")
    response = input("Do you want to test on the live website with Selenium? (y/n): ")
    
    if response.lower() in ['y', 'yes']:
        try:
            test_live_selectors()
        except Exception as e:
            print(f"\n❌ Error during live testing: {e}")
            print("Make sure you have Chrome and chromedriver installed!")
            print("Install with: pip install selenium")
    else:
        print("\n✅ Skipping live tests. Run again and choose 'y' to test with Selenium.")
    
    print("\n\n📚 SUMMARY:")
    print("━" * 70)
    print("BEST SELECTORS (in order):")
    print("  1. ID attributes:              By.ID, 'element-id'")
    print("  2. Unique attributes:          By.CSS_SELECTOR, 'a[href=\"/specific\"]'")
    print("  3. Data attributes:            By.CSS_SELECTOR, '[data-testid=\"btn\"]'")
    print("  4. Text content:               By.XPATH, '//button[text()=\"Click\"]'")
    print("  5. Multiple classes:           By.CSS_SELECTOR, '.btn.primary.large'")
    print("  ❌ AVOID: Single generic classes, position-based selectors")
    print("━" * 70)

if __name__ == "__main__":
    main()
