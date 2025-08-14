#!/usr/bin/env python3
"""
Script to add Tamil political news post to the blog backend
Run this script to add sample Tamil content to your blog
"""

import requests
import json

# Backend API URL
API_URL = "http://localhost:8000"

# Tamil political news post
tamil_post = {
    "title": "தமிழ்நாட்டில் புதிய கல்வி கொள்கை: மாணவர்களுக்கு இலவச டேப்லெட்",
    "content": """தமிழ்நாடு அரசு மாணவர்களின் கல்வித் தரத்தை மேம்படுத்தும் நோக்கில் புதிய கல்வி கொள்கையை அறிவித்துள்ளது. இந்த கொள்கையின் கீழ், அரசுப் பள்ளிகளில் படிக்கும் அனைத்து மாணவர்களுக்கும் இலவச டேப்லெட் வழங்கப்படும்.

**முக்கிய அம்சங்கள்:**

• 9-12 வகுப்பு மாணவர்களுக்கு இலவச டேப்லெட்
• டிஜிட்டல் கல்வி உள்ளடக்கம்
• ஆன்லைன் வகுப்புகளுக்கான ஆதரவு
• இணைய இணைப்பு வசதி

கல்வி அமைச்சர் கூறுகையில், "இந்த முயற்சி மூலம் கிராமப்புற மாணவர்களும் நவீன கல்வி முறையில் பயன்பெற முடியும். தொழில்நுட்பத்தின் மூலம் கல்வியில் சமத்துவத்தை கொண்டு வர இது உதவும்" என்றார்.

**செயல்படுத்தல் திட்டம்:**

முதல் கட்டமாக சென்னை, கோவை, மதுரை ஆகிய மாவட்டங்களில் இந்த திட்டம் தொடங்கப்படும். பின்னர் படிப்படியாக மற்ற மாவட்டங்களுக்கும் விரிவுபடுத்தப்படும்.

இந்த திட்டத்திற்காக 500 கோடி ரூபாய் ஒதுக்கப்பட்டுள்ளது. மாணவர்களின் கல்வி முன்னேற்றத்தை கண்காணிக்க சிறப்பு மென்பொருள் உருவாக்கப்படும்.

**பெற்றோர்களின் வரவேற்பு:**

பெற்றோர்கள் இந்த முயற்சியை வரவேற்றுள்ளனர். "எங்கள் குழந்தைகளுக்கு நவீன கல்வி கிடைப்பது மகிழ்ச்சி அளிக்கிறது" என்று ஒரு பெற்றோர் தெரிவித்தார்.

இந்த திட்டம் அடுத்த கல்வி ஆண்டு முதல் செயல்படுத்தப்படும் என்று அரசு அறிவித்துள்ளது.""",
    "author": "ராஜேஷ் குமார்",
    "excerpt": "தமிழ்நாடு அரசு அரசுப் பள்ளி மாணவர்களுக்கு இலவச டேப்லெட் வழங்கும் புதிய கல்வி கொள்கையை அறிவித்துள்ளது. இந்த முயற்சி மூலம் டிஜிட்டல் கல்வியில் சமத்துவத்தை கொண்டு வர இலக்கு.",
    "tags": ["அரசியல்", "கல்வி", "தமிழ்நாடு", "டிஜிட்டல்"],
    "image_url": "https://images.unsplash.com/photo-1503676260728-1c00da094a0b?w=800&h=600&fit=crop",
    "read_time": 3
}

def add_tamil_post():
    """Add Tamil political news post to the backend"""
    try:
        response = requests.post(f"{API_URL}/posts/", json=tamil_post)
        if response.status_code == 200 or response.status_code == 201:
            print("✅ Tamil political news post added successfully!")
            print(f"Post ID: {response.json().get('id', 'N/A')}")
        else:
            print(f"❌ Failed to add post. Status: {response.status_code}")
            print(f"Response: {response.text}")
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to backend. Make sure the FastAPI server is running on http://localhost:8000")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("Adding Tamil political news post to blog...")
    add_tamil_post()