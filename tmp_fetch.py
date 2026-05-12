#!/usr/bin/env python3
from scrapling import Fetcher
import re
import sys

url = sys.argv[1] if len(sys.argv) > 1 else 'https://mp.weixin.qq.com/s/ucHuyomTZ6X2q_tL3wHQQg'
fetcher = Fetcher()
page = fetcher.get(url)
html = page.html_content

# Find js_content
pattern = r'id=["\']js_content["\'][^>]*>(.*?)(?=<div[^>]*id=["\']js_content|$)'
match = re.search(pattern, html, re.DOTALL)
if match:
    content = match.group(1)
    # Remove style and script tags
    content = re.sub(r'<style[^>]*>.*?</style>', '', content, flags=re.DOTALL)
    content = re.sub(r'<script[^>]*>.*?</script>', '', content, flags=re.DOTALL)
    content = re.sub(r'<[^>]+>', ' ', content)
    content = re.sub(r'\s+', ' ', content).strip()
    print(content[:30000])
else:
    print('js_content not found')
