# generate_html.py

import os
import psycopg2
import webbrowser
from datetime import datetime

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        database=os.getenv("DB_NAME", "macro_research"),
        user=os.getenv("DB_USER", "analyst"),
        password=os.getenv("DB_PASSWORD", "research_secure_password_2026")
    )

def generate_html_dashboard():
    print("Querying cloud research database...")
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM research_channels;")
        total_channels = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM research_documents;")
        total_docs = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT d.document_title, c.analyst_name, c.macro_category_tag, d.published_timestamp, d.permalink_url, d.body_content_raw
            FROM research_documents d
            JOIN research_channels c ON d.channel_id = c.channel_id
            ORDER BY d.published_timestamp DESC 
            LIMIT 150;
        """)
        articles = cursor.fetchall()
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"❌ Database linkage failed: {e}")
        return

    print("Compiling responsive interface structures...")
    
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Macro Intelligence Terminal</title>
    <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
</head>
<body class="bg-gray-950 text-gray-100 font-sans antialiased min-h-screen">
    <div class="max-w-6xl mx-auto px-4 py-8">
        
        <!-- Header -->
        <header class="border-b border-gray-800 pb-6 mb-8 flex justify-between items-center">
            <div>
                <h1 class="text-3xl font-bold tracking-tight text-white">Macro Intelligence Terminal</h1>
                <p class="text-sm text-gray-400 mt-1">Unified pipeline for independent Substack research networks</p>
            </div>
            <div class="text-right text-xs text-gray-500">
                System Refresh: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            </div>
        </header>

        <!-- Stats Counter -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-8">
            <div class="bg-gray-900/60 p-6 rounded-xl border border-gray-800">
                <span class="text-xs font-semibold uppercase tracking-wider text-gray-400">Monitored Ingestion Feeds</span>
                <div class="text-3xl font-extrabold text-blue-400 mt-1">{total_channels}</div>
            </div>
            <div class="bg-gray-900/60 p-6 rounded-xl border border-gray-800">
                <span class="text-xs font-semibold uppercase tracking-wider text-gray-400">Total System Documents</span>
                <div class="text-3xl font-extrabold text-emerald-400 mt-1">{total_docs}</div>
            </div>
        </div>

        <!-- Filter Controls Panel -->
        <div class="bg-gray-900/40 p-6 rounded-xl border border-gray-800 mb-8 space-y-4">
            <div>
                <label for="searchBar" class="block text-xs font-semibold uppercase tracking-wider text-gray-400 mb-2">Instant Terminal Search</label>
                <input type="text" id="searchBar" onkeyup="filterTerminalData()" placeholder="Type to instantly filter titles, authors, keywords..." 
                       class="w-full bg-gray-950 border border-gray-800 rounded-lg px-4 py-2.5 text-gray-100 placeholder-gray-600 focus:outline-none focus:border-blue-500 transition">
            </div>
            
            <div>
                <span class="block text-xs font-semibold uppercase tracking-wider text-gray-400 mb-2">Filter by Category Focus</span>
                <div class="flex flex-wrap gap-2" id="categoryButtonGroup">
                    <button onclick="setCategoryFilter('all')" class="category-btn active px-3 py-1.5 text-xs font-medium rounded-lg border bg-blue-600 border-blue-500 text-white transition cursor-pointer">All Streams</button>
                    <button onclick="setCategoryFilter('global_macro_regimes')" class="category-btn px-3 py-1.5 text-xs font-medium rounded-lg border bg-gray-950 border-gray-800 text-gray-400 hover:text-gray-200 transition cursor-pointer">Global Macro</button>
                    <button onclick="setCategoryFilter('monetary_plumbing_liquidity')" class="category-btn px-3 py-1.5 text-xs font-medium rounded-lg border bg-gray-950 border-gray-800 text-gray-400 hover:text-gray-200 transition cursor-pointer">Liquidity & Plumbing</button>
                    <button onclick="setCategoryFilter('energy_commodities_geopolitics')" class="category-btn px-3 py-1.5 text-xs font-medium rounded-lg border bg-gray-950 border-gray-800 text-gray-400 hover:text-gray-200 transition cursor-pointer">Geopolitics & Energy</button>
                    <button onclick="setCategoryFilter('trade_labor_production')" class="category-btn px-3 py-1.5 text-xs font-medium rounded-lg border bg-gray-950 border-gray-800 text-gray-400 hover:text-gray-200 transition cursor-pointer">Trade & Production</button>
                    <button onclick="setCategoryFilter('china_asiapacific_macro')" class="category-btn px-3 py-1.5 text-xs font-medium rounded-lg border bg-gray-950 border-gray-800 text-gray-400 hover:text-gray-200 transition cursor-pointer">China & Asia-Pac</button>
                    <button onclick="setCategoryFilter('technology_macro_cycles')" class="category-btn px-3 py-1.5 text-xs font-medium rounded-lg border bg-gray-950 border-gray-800 text-gray-400 hover:text-gray-200 transition cursor-pointer">Tech & Silicon Cycles</button>
                    <button onclick="setCategoryFilter('tactical_execution_structure')" class="category-btn px-3 py-1.5 text-xs font-medium rounded-lg border bg-gray-950 border-gray-800 text-gray-400 hover:text-gray-200 transition cursor-pointer">Tactical & Equities</button>
                </div>
            </div>
        </div>

        <div class="text-xs text-gray-500 mb-4 px-1" id="visibleCounter">Showing all loaded documents</div>

        <!-- Main Feed Workspace Grid -->
        <div class="space-y-4" id="terminalFeedContainer">"""

    for title, analyst, tag, pub_date, url, content in articles:
        clean_text = content.replace("<p>", "").replace("</p>", "").replace("<br>", "").replace("<strong>", "").replace("</strong>", "")
        snippet = clean_text[:240].strip() + "..."
        display_tag = tag.replace("_", " ").title()
        
        if isinstance(pub_date, datetime):
            formatted_date = pub_date.strftime('%b %d, %Y • %H:%M')
        else:
            formatted_date = str(pub_date)[:16]

        html_content += f"""
            <div class="article-card bg-gray-900/30 hover:bg-gray-900/60 transition p-6 rounded-xl border border-gray-800/80 flex flex-col justify-between" data-category="{tag}">
                <div>
                    <div class="flex items-center gap-2 mb-2">
                        <span class="px-2 py-0.5 text-xs font-medium rounded-md border bg-gray-800 text-gray-300 border-gray-700">
                            {display_tag}
                        </span>
                        <span class="article-analyst text-sm font-semibold text-gray-200">{analyst}</span>
                        <span class="text-xs text-gray-500">•</span>
                        <span class="text-xs text-gray-500">{formatted_date}</span>
                    </div>
                    <h3 class="article-title text-lg font-bold text-white mb-2">
                        <a href="{url}" target="_blank" class="hover:text-blue-400 transition">{title}</a>
                    </h3>
                    <p class="article-snippet text-gray-400 text-sm leading-relaxed mb-4">{snippet}</p>
                </div>
                <div class="flex justify-end">
                    <a href="{url}" target="_blank" class="text-xs font-medium text-blue-400 hover:underline flex items-center gap-1">
                        Read Original Document →
                    </a>
                </div>
            </div>"""

    # EMBEDDED REAL-TIME ENGINE
    html_content += """</div></div>
    
    <script>
        let selectedCategoryFilter = 'all';

        function setCategoryFilter(category) {
            selectedCategoryFilter = category;
            
            const buttons = document.querySelectorAll('.category-btn');
            buttons.forEach(btn => {
                btn.classList.remove('bg-blue-600', 'border-blue-500', 'text-white', 'active');
                btn.classList.add('bg-gray-950', 'border-gray-800', 'text-gray-400');
            });

            const targetButton = event.currentTarget;
            targetButton.classList.remove('bg-gray-950', 'border-gray-800', 'text-gray-400');
            targetButton.classList.add('bg-blue-600', 'border-blue-500', 'text-white', 'active');

            filterTerminalData();
        }

        function filterTerminalData() {
            const searchQuery = document.getElementById('searchBar').value.toLowerCase();
            const cards = document.querySelectorAll('.article-card');
            let visibleCount = 0;

            cards.forEach(card => {
                const title = card.querySelector('.article-title').innerText.toLowerCase();
                const analyst = card.querySelector('.article-analyst').innerText.toLowerCase();
                const snippet = card.querySelector('.article-snippet').innerText.toLowerCase();
                const cardCategory = card.getAttribute('data-category');

                const matchesSearch = title.includes(searchQuery) || analyst.includes(searchQuery) || snippet.includes(searchQuery);
                const matchesCategory = (selectedCategoryFilter === 'all') || (cardCategory === selectedCategoryFilter);

                if (matchesSearch && matchesCategory) {
                    card.style.display = 'block';
                    visibleCount++;
                } else {
                    card.style.display = 'none';
                }
            });

            const counterElement = document.getElementById('visibleCounter');
            counterElement.innerText = `Displaying ${visibleCount} matching research records matching filter metrics`;
        }
    </script>
</body>
</html>"""

    output_filename = "dashboard.html"
    with open(output_filename, "w", encoding="utf-8") as f:
        f.write(html_content)
        
    print(f"🎉 Compiled interactive HTML workspace view outputted to {output_filename}")
    
    if os.getenv("DB_HOST") is None or os.getenv("DB_HOST") == "localhost":
        full_path = os.path.abspath(output_filename)
        webbrowser.open(f"file://{full_path}")

if __name__ == "__main__":
    generate_html_dashboard()