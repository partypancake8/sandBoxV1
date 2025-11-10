import requests
from bs4 import BeautifulSoup
import json
import xml.etree.ElementTree as ET

print("=" * 70)
print("🌐 HTTP REQUESTS & DATA FORMATS EXPLAINED")
print("=" * 70)

# ============================================
# 1. FETCHING HTML (what we've been doing)
# ============================================

print("\n1️⃣  FETCHING HTML")
print("-" * 70)

response = requests.get("https://noahfeller.com/")
print(f"Status Code: {response.status_code}")
print(f"Content-Type: {response.headers['Content-Type']}")
print(f"Content Length: {len(response.text)} characters")

# Parse HTML with Beautiful Soup
soup = BeautifulSoup(response.text, 'html.parser')
title = soup.title.string if soup.title else "No title"
print(f"Page Title: {title}")

# ============================================
# 2. FETCHING JSON (API responses)
# ============================================

print("\n\n2️⃣  FETCHING JSON (API Example)")
print("-" * 70)

# Example: GitHub API
api_url = "https://api.github.com/users/github"
response = requests.get(api_url)

print(f"Status Code: {response.status_code}")
print(f"Content-Type: {response.headers['Content-Type']}")

# Parse JSON
data = response.json()  # ← No Beautiful Soup needed!
print(f"\nUser: {data['login']}")
print(f"Name: {data['name']}")
print(f"Public Repos: {data['public_repos']}")
print(f"Followers: {data['followers']}")

# ============================================
# 3. FETCHING XML (less common now)
# ============================================

print("\n\n3️⃣  FETCHING XML")
print("-" * 70)

# Create example XML (many APIs used to return XML)
xml_string = """
<?xml version="1.0"?>
<projects>
    <project>
        <title>Social Media Histories</title>
        <description>Website archiving social media evolution</description>
        <url>https://noahfeller.com/social-media-histories</url>
    </project>
    <project>
        <title>IRIS</title>
        <description>NASA SUITS Challenge 2024</description>
        <url>https://noahfeller.com/iris</url>
    </project>
</projects>
"""

# Parse XML
root = ET.fromstring(xml_string)
print("Parsing XML data:\n")

for project in root.findall('project'):
    title = project.find('title').text
    desc = project.find('description').text
    url = project.find('url').text
    print(f"Project: {title}")
    print(f"  Description: {desc}")
    print(f"  URL: {url}\n")

# ============================================
# COMPARISON TABLE
# ============================================

print("\n" + "=" * 70)
print("📊 COMPARISON: HTML vs JSON vs XML")
print("=" * 70)

print("""
┌─────────────┬───────────────────┬──────────────────┬─────────────────┐
│ Format      │ HTML              │ JSON             │ XML             │
├─────────────┼───────────────────┼──────────────────┼─────────────────┤
│ Purpose     │ Web pages         │ APIs/Data        │ APIs/Config     │
│ Readable?   │ Complex           │ Very easy        │ Verbose         │
│ Parser      │ BeautifulSoup     │ json.loads()     │ xml.etree       │
│ Common Use  │ Web scraping      │ REST APIs        │ SOAP APIs       │
│ Speed       │ Slow              │ Fast             │ Medium          │
└─────────────┴───────────────────┴──────────────────┴─────────────────┘
""")

# ============================================
# PRACTICAL EXAMPLES
# ============================================

print("\n" + "=" * 70)
print("💡 PRACTICAL EXAMPLES")
print("=" * 70)

print("\n📌 Example 1: Scraping HTML")
print("-" * 70)
print("""
# Use Beautiful Soup for websites
response = requests.get("https://example.com")
soup = BeautifulSoup(response.text, 'html.parser')
title = soup.find('h1').text
""")

print("\n📌 Example 2: Using a JSON API")
print("-" * 70)
print("""
# Use .json() for APIs
response = requests.get("https://api.github.com/users/username")
data = response.json()
print(data['name'])  # Direct access to data!
""")

print("\n📌 Example 3: Parsing XML")
print("-" * 70)
print("""
# Use xml.etree for XML data
response = requests.get("https://api.example.com/data.xml")
root = ET.fromstring(response.content)
for item in root.findall('item'):
    print(item.find('name').text)
""")

# ============================================
# WHEN TO USE WHAT?
# ============================================

print("\n\n" + "=" * 70)
print("🎯 WHEN TO USE WHAT?")
print("=" * 70)

print("""
✅ Use HTML + BeautifulSoup when:
   • Scraping websites (news, products, blogs)
   • Extracting content from web pages
   • No official API available

✅ Use JSON + requests.json() when:
   • Working with modern APIs (Twitter, GitHub, etc.)
   • Building apps that consume API data
   • Speed and simplicity matter

✅ Use XML when:
   • Working with older APIs
   • SOAP web services
   • RSS feeds
   • Config files (pom.xml, .csproj)

❌ Avoid Selenium when:
   • Data is available via HTML or API
   • Speed matters
   • You don't need JavaScript rendering
""")

# ============================================
# BONUS: Making different types of requests
# ============================================

print("\n\n" + "=" * 70)
print("🔧 HTTP REQUEST METHODS")
print("=" * 70)

print("""
GET    - Retrieve data
  requests.get("https://api.example.com/users")

POST   - Send data (create)
  requests.post("https://api.example.com/users", json={"name": "John"})

PUT    - Update data (replace)
  requests.put("https://api.example.com/users/1", json={"name": "Jane"})

PATCH  - Update data (modify)
  requests.patch("https://api.example.com/users/1", json={"age": 30})

DELETE - Delete data
  requests.delete("https://api.example.com/users/1")
""")

print("\n" + "=" * 70)
print("✨ Summary:")
print("   • HTML → BeautifulSoup (for websites)")
print("   • JSON → response.json() (for APIs)")
print("   • XML → xml.etree (for old APIs/feeds)")
print("   • fetch → JavaScript (browser/Node.js)")
print("   • requests → Python (our tool of choice)")
print("=" * 70)
