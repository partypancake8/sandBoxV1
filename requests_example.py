import requests
from bs4 import BeautifulSoup

# ============================================
# REQUESTS + BEAUTIFUL SOUP (No Selenium)
# ============================================

def scrape_with_requests():
    """Extract data using requests - no browser needed!"""
    
    print("🌐 Fetching page with requests (no browser)...\n")
    
    # Just fetch the HTML
    url = "https://noahfeller.com/"
    response = requests.get(url)
    
    # Parse with Beautiful Soup
    soup = BeautifulSoup(response.text, 'html.parser')
    
    print("=" * 60)
    print("📄 EXTRACTING DATA WITH BEAUTIFUL SOUP")
    print("=" * 60)
    
    # Extract page title
    title = soup.title.string if soup.title else "No title"
    print(f"\n📌 Page Title: {title}")
    
    # Find all project cards (no selectors needed - just find/select)
    print("\n🗂️  Finding Projects:")
    print("-" * 60)
    
    # Method 1: Find by tag and class
    project_headings = soup.find_all('h6', class_='framer-text')
    print(f"\nFound {len(project_headings)} projects:")
    for i, heading in enumerate(project_headings, 1):
        print(f"  {i}. {heading.text.strip()}")
    
    # Method 2: Find links to project pages
    print("\n🔗 Project Links:")
    print("-" * 60)
    
    project_links = []
    for link in soup.find_all('a', href=True):
        href = link.get('href')
        # Filter for project pages (not homepage or about)
        if href.startswith('./') and href not in ['./', './about']:
            project_links.append(href)
    
    # Remove duplicates
    unique_links = list(set(project_links))
    for link in unique_links:
        print(f"  • https://noahfeller.com{link[1:]}")
    
    # Method 3: Extract specific data from cards
    print("\n📊 Project Details:")
    print("-" * 60)
    
    # Find all project cards
    cards = soup.find_all('a', class_='framer-nhNYg')
    
    for card in cards[:3]:  # Show first 3
        # Extract title
        title_elem = card.find('h6')
        title = title_elem.text.strip() if title_elem else "No title"
        
        # Extract description
        desc_elem = card.find('p')
        description = desc_elem.text.strip() if desc_elem else "No description"
        
        # Extract link
        href = card.get('href', 'No link')
        
        print(f"\n📁 {title}")
        print(f"   Description: {description[:60]}...")
        print(f"   Link: {href}")
    
    # Method 4: Navigate to a project page and scrape it
    print("\n\n" + "=" * 60)
    print("🔍 SCRAPING A PROJECT PAGE")
    print("=" * 60)
    
    # Get the Social Media Histories page
    project_url = "https://noahfeller.com/social-media-histories"
    print(f"\n⏳ Fetching: {project_url}")
    
    project_response = requests.get(project_url)
    project_soup = BeautifulSoup(project_response.text, 'html.parser')
    
    # Extract all headings from project page
    print("\n📝 Headings on project page:")
    headings = project_soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
    for heading in headings[:10]:
        print(f"   {heading.name.upper()}: {heading.text.strip()[:70]}")
    
    # Extract all images
    print("\n🖼️  Images on project page:")
    images = project_soup.find_all('img')
    print(f"   Found {len(images)} images")
    for img in images[:5]:
        src = img.get('src', 'No src')
        alt = img.get('alt', 'No alt text')
        print(f"   • {alt}: {src[:60]}...")

# ============================================
# COMPARISON: When to use what?
# ============================================

def comparison():
    print("\n\n" + "=" * 60)
    print("⚖️  REQUESTS vs SELENIUM")
    print("=" * 60)
    
    print("\n✅ Use REQUESTS when:")
    print("   • Page content is in the HTML (no JavaScript rendering)")
    print("   • You just need to extract data (no clicking/typing)")
    print("   • Speed matters (requests is 10-100x faster)")
    print("   • Running on a server without a GUI")
    
    print("\n✅ Use SELENIUM when:")
    print("   • Page loads content with JavaScript")
    print("   • You need to interact (click, type, scroll)")
    print("   • You need to login or fill forms")
    print("   • Content appears after user actions")
    
    print("\n💡 Pro Tip:")
    print("   Try requests + Beautiful Soup first. If the data you need")
    print("   isn't in the HTML, THEN switch to Selenium.")

# ============================================
# ADVANCED: Using requests for multiple pages
# ============================================

def scrape_multiple_pages():
    """Scrape all project pages efficiently"""
    
    print("\n\n" + "=" * 60)
    print("🚀 SCRAPING MULTIPLE PAGES WITH REQUESTS")
    print("=" * 60)
    
    base_url = "https://noahfeller.com"
    
    # First, get all project links from homepage
    response = requests.get(base_url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    project_links = []
    for link in soup.find_all('a', href=True):
        href = link.get('href')
        if href.startswith('./') and href not in ['./', './about']:
            project_links.append(href)
    
    # Remove duplicates
    unique_links = list(set(project_links))
    
    print(f"\n📂 Found {len(unique_links)} project pages to scrape\n")
    
    # Scrape each project page
    all_projects = []
    
    for link in unique_links[:2]:  # Limit to 2 for demo
        # Convert relative URL to absolute
        full_url = base_url + link[1:]
        
        print(f"⏳ Scraping: {full_url}")
        
        try:
            page_response = requests.get(full_url)
            page_soup = BeautifulSoup(page_response.text, 'html.parser')
            
            # Extract data
            title = page_soup.title.string if page_soup.title else "No title"
            headings = [h.text.strip() for h in page_soup.find_all(['h1', 'h2'])]
            
            all_projects.append({
                'url': full_url,
                'title': title,
                'headings': headings[:3]
            })
            
            print(f"   ✅ Extracted: {title}")
            
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    # Display results
    print("\n📊 Summary of scraped projects:")
    print("-" * 60)
    for project in all_projects:
        print(f"\n{project['title']}")
        print(f"URL: {project['url']}")
        print(f"Headings: {', '.join(project['headings'][:2])}")

# ============================================
# Run the examples
# ============================================

if __name__ == "__main__":
    scrape_with_requests()
    comparison()
    
    print("\n")
    run_multi = input("Scrape multiple project pages? (y/n): ")
    if run_multi.lower() in ['y', 'yes']:
        scrape_multiple_pages()
    
    print("\n✨ Done! This was all done with requests (no browser needed!)")
