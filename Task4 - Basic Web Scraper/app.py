from flask import Flask, render_template, request, jsonify
import requests
from bs4 import BeautifulSoup
from collections import Counter
import re
from urllib.parse import urlparse

app = Flask(__name__)

def scrape_news_headlines(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        found_headlines = set()

        selectors = [
            'h1', 'h2', 'h3', 'p.headline', 'a.story-link',
            'div.headline-container a', 'article h2'
        ]

        for selector in selectors:
            elements = soup.select(selector)
            for element in elements:
                text = element.get_text(strip=True)
                if len(text) > 15 and re.search(r'[a-zA-Z]', text):
                    found_headlines.add(text)
        
        headline_counts = Counter(found_headlines)
        sorted_headlines = sorted(list(headline_counts.keys()), key=len, reverse=True)
        
        return sorted_headlines[:20]
    
    except requests.exceptions.RequestException:
        return {'error': 'A network error occurred or the URL is invalid.'}
    except Exception:
        return {'error': 'An error occurred during parsing.'}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/scrape', methods=['POST'])
def scrape():
    data = request.get_json()
    url = data.get('url')

    if not url:
        return jsonify({'error': 'URL not provided.'}), 400

    parsed_url = urlparse(url)
    if not (parsed_url.scheme and parsed_url.netloc):
        return jsonify({'error': 'Invalid URL format. Please include http:// or https://'}), 400

    headlines = scrape_news_headlines(url)
    
    return jsonify({'headlines': headlines})

if __name__ == '__main__':
    app.run(debug=True)