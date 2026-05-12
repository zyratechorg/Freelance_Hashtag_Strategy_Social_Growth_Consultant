import os

button_html = """
    <!-- Back to Top Button -->
    <button id="back-to-top" class="fixed bottom-8 right-8 z-50 p-3 rounded-full bg-primary text-white shadow-2xl shadow-primary/40 transform translate-y-20 opacity-0 transition-all duration-500 hover:scale-110 hover:bg-violet-600 focus:outline-none">
        <i data-lucide="arrow-up" class="w-6 h-6"></i>
    </button>
"""

for filename in os.listdir('.'):
    if filename.endswith('.html'):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if 'id="back-to-top"' in content:
            print(f"Skipping {filename}, button already exists.")
            continue
            
        if '</body>' in content:
            new_content = content.replace('</body>', button_html + '</body>')
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated {filename}")
        else:
            print(f"Could not find </body> in {filename}")
