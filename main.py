# main.py

import os
import requests
import feedparser
from datetime import datetime
import psycopg2
from psycopg2.extras import execute_values
from config import TARGET_SOURCES

def get_db_connection():
    # Reads Render Environment Variables automatically, falls back to local if blank
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        database=os.getenv("DB_NAME", "macro_research"),
        user=os.getenv("DB_USER", "analyst"),
        password=os.getenv("DB_PASSWORD", "research_secure_password_2026")
    )

def seed_channels(cursor):
    print("🔄 Syncing modern roster configurations to database layers...")
    all_sources = []
    for category, sources in TARGET_SOURCES.items():
        for s in sources:
            all_sources.append((
                s["name"], "substack", s["identifier"], s["endpoint"], category
            ))
            
    query = """
        INSERT INTO research_channels (analyst_name, platform_type, platform_handle, api_endpoint_url, macro_category_tag)
        VALUES %s
        ON CONFLICT (platform_type, platform_handle) 
        DO UPDATE SET api_endpoint_url = EXCLUDED.api_endpoint_url, macro_category_tag = EXCLUDED.macro_category_tag;
    """
    execute_values(cursor, query, all_sources)
    print("✅ System channel records successfully mapped.")

def harvest_intelligence_pipeline():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    seed_channels(cursor)
    conn.commit()
    
    cursor.execute("SELECT channel_id, analyst_name, api_endpoint_url FROM research_channels WHERE is_active_tracking = TRUE;")
    active_channels = cursor.fetchall()
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    print(f"\n🚀 Initiating harvest loop across {len(active_channels)} independent streams...")
    
    for channel_id, name, url in active_channels:
        print(f" -> Contacting feed for: {name}...")
        try:
            response = requests.get(url, headers=headers, timeout=15)
            if response.status_code != 200:
                print(f"    ⚠️ Skipped: Server responded with status code {response.status_code}")
                continue
            
            feed = feedparser.parse(response.content)
            parsed_articles = []
            
            for entry in feed.entries:
                guid = entry.get("id", entry.get("link", ""))
                title = entry.get("title", "Untitled Post")
                link = entry.get("link", "")
                
                content = ""
                if "content" in entry:
                    content = entry.content[0].value
                elif "summary" in entry:
                    content = entry.summary
                    
                pub_date = entry.get("published", datetime.now().isoformat())
                
                parsed_articles.append({
                    "signature": guid, "title": title, "link": link, "content": content, "published_at": pub_date
                })
                
            new_saves = 0
            for art in parsed_articles:
                try:
                    cursor.execute("""
                        INSERT INTO research_documents (channel_id, unique_item_signature, document_title, author_name, body_content_raw, permalink_url, published_timestamp)
                        VALUES (%s, %s, %s, %s, %s, %s, %s)
                        ON CONFLICT (channel_id, unique_item_signature) DO NOTHING;
                    """, (channel_id, art["signature"], art["title"], name, art["content"], art["link"], art["published_at"]))
                    new_saves += cursor.rowcount
                except Exception:
                    continue
                    
            if new_saves > 0:
                print(f"    📥 Success: Saved {new_saves} fresh research items.")
            else:
                print("    💤 Checked. No new entries found.")
            conn.commit()
            
        except Exception as web_err:
            print(f"    ❌ Network bottleneck for {name}: {web_err}")
            continue

    cursor.close()
    conn.close()
    print("\n🏁 Harvest execution cycle finalized safely.")

if __name__ == "__main__":
    harvest_intelligence_pipeline()