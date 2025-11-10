from bs4 import BeautifulSoup
import requests

# Fetch a page
url = "https://noahfeller.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

print("=" * 60)
print("🔍 FINDING SELECTORS FOR AUTOMATION")
print("=" * 60)

# Method 1: Find by ID
print("\n1️⃣ Find by ID:")
element = soup.find(id='main')
if element:
    print(f"   Selector: #main")
    print(f"   Element: <{element.name} id='main'>")

# Method 2: Find by Class
print("\n2️⃣ Find by Class:")
cards = soup.find_all(class_='framer-bhrw5z')
if cards:
    print(f"   Found {len(cards)} elements with class 'framer-bhrw5z'")
    print(f"   Selector: .framer-bhrw5z")
    print(f"   First element: <{cards[0].name} class='{cards[0].get('class')}'>")

# Method 3: Find by Tag Name
print("\n3️⃣ Find by Tag:")
links = soup.find_all('a')
print(f"   Found {len(links)} <a> tags")
print(f"   Selector: a")
if links:
    print(f"   First link href: {links[0].get('href')}")

# Method 4: Find by Attribute
print("\n4️⃣ Find by Attribute:")
framer_links = soup.find_all('a', {'data-framer-name': True})
if framer_links:
    print(f"   Found {len(framer_links)} links with data-framer-name")
    print(f"   Selector: a[data-framer-name]")
    print(f"   First: {framer_links[0].get('data-framer-name')}")

# Method 5: Find by href attribute
print("\n5️⃣ Find specific links:")
social_media_link = soup.find('a', href='./social-media-histories')
if social_media_link:
    print(f"   Found link to social-media-histories")
    print(f"   Selector: a[href='./social-media-histories']")
    print(f"   Text: {social_media_link.text.strip()[:50]}")

# Method 6: CSS Selectors (most powerful)
print("\n6️⃣ CSS Selectors:")
# Find all h6 with specific class
headings = soup.select('h6.framer-text')
print(f"   h6.framer-text → Found {len(headings)} headings")
if headings:
    for h in headings[:3]:
        print(f"      • {h.text.strip()[:40]}")

# Find nested elements
nested = soup.select('div.framer-bhrw5z a')
print(f"\n   div.framer-bhrw5z a → Found {len(nested)} links inside cards")

# Method 7: Find by text content
print("\n7️⃣ Find by Text Content:")
elements = soup.find_all(string='Social Media Histories')
print(f"   Found {len(elements)} elements containing 'Social Media Histories'")
if elements:
    parent = elements[0].parent
    print(f"   Parent tag: <{parent.name} class='{parent.get('class')}'>")

# Method 8: Get all attributes for automation
print("\n8️⃣ Extract All Attributes (for Selenium/Playwright):")
first_card = soup.find('a', class_='framer-bhrw5z')
if first_card:
    print(f"   Tag: {first_card.name}")
    print(f"   Attributes:")
    for attr, value in first_card.attrs.items():
        if isinstance(value, list):
            value = ' '.join(value)
        print(f"      • {attr}: {str(value)[:60]}")

# Generate Selenium/Playwright selectors
print("\n" + "=" * 60)
print("📝 GENERATED SELECTORS FOR AUTOMATION TOOLS:")
print("=" * 60)

print("\n🔹 Selenium (Python):")
print("   driver.find_element(By.CSS_SELECTOR, 'a[href=\"./social-media-histories\"]')")
print("   driver.find_element(By.CLASS_NAME, 'framer-bhrw5z')")
print("   driver.find_element(By.XPATH, '//h6[text()=\"Social Media Histories\"]')")

print("\n🔹 Playwright (Python):")
print("   page.locator('a[href=\"./social-media-histories\"]')")
print("   page.locator('.framer-bhrw5z')")
print("   page.get_by_text('Social Media Histories')")

print("\n🔹 JavaScript/Puppeteer:")
print("   await page.click('a[href=\"./social-media-histories\"]')")
print("   await page.$('.framer-bhrw5z')")
