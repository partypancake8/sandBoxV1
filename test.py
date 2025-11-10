from bs4 import BeautifulSoup
import os
import glob

def analyze_website(directory="noahfeller.com"):
    """Analyze a website downloaded with wget"""
    
    print(f"🔍 Analyzing website in '{directory}' directory...\n")
    
    # Find all HTML files
    html_files = glob.glob(f"{directory}/**/*.html", recursive=True)
    
    if not html_files:
        print(f"❌ No HTML files found in '{directory}'. Make sure wget downloaded the site.")
        return
    
    print(f"📄 Found {len(html_files)} HTML pages\n")
    print("=" * 60)
    
    # Analyze each HTML file
    for html_file in html_files:
        print(f"\n📝 {html_file}")
        print("-" * 60)
        
        with open(html_file, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')
        
        # Extract title
        title = soup.title.string if soup.title else "No title"
        print(f"Title: {title}")
        
        # Count elements
        print(f"\nElements:")
        print(f"  • Images: {len(soup.find_all('img'))}")
        print(f"  • Links: {len(soup.find_all('a'))}")
        print(f"  • Headings (h1-h6): {len(soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']))}")
        print(f"  • Paragraphs: {len(soup.find_all('p'))}")
        
        # Extract all headings
        headings = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
        if headings:
            print(f"\nHeadings:")
            for heading in headings[:10]:  # Show first 10
                print(f"  • {heading.name.upper()}: {heading.text.strip()[:60]}")
        
        # Extract project cards (specific to Noah's site)
        project_cards = soup.find_all('h6', class_='framer-text')
        if project_cards:
            print(f"\nProjects found:")
            for card in project_cards:
                print(f"  • {card.text.strip()}")
    
    print("\n" + "=" * 60)
    
    # Count all files
    all_files = glob.glob(f"{directory}/**/*.*", recursive=True)
    print(f"\n📊 Summary:")
    print(f"  • Total files: {len(all_files)}")
    print(f"  • HTML pages: {len(html_files)}")
    print(f"  • Images: {len([f for f in all_files if f.endswith(('.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp'))])}")
    print(f"  • CSS files: {len([f for f in all_files if f.endswith('.css')])}")
    print(f"  • JS files: {len([f for f in all_files if f.endswith('.js')])}")

# Run the analyzer
# Change 'noahfeller.com' to whatever directory wget created
analyze_website("noahfeller.com")