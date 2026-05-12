import os
import re

button_html = """
    <!-- Back to Top Button -->
    <button id="back-to-top" class="fixed bottom-8 right-8 z-50 w-14 h-14 rounded-full bg-slate-900/80 dark:bg-white/10 backdrop-blur-md text-primary shadow-2xl transform translate-y-20 opacity-0 transition-all duration-500 hover:scale-110 focus:outline-none flex items-center justify-center border border-slate-200 dark:border-white/10">
        <svg class="absolute inset-0 w-full h-full -rotate-90" viewBox="0 0 100 100">
            <circle class="text-slate-200 dark:text-white/5" stroke="currentColor" stroke-width="4" fill="transparent" r="45" cx="50" cy="50"></circle>
            <circle id="back-to-top-progress" class="text-primary transition-all duration-100" stroke="currentColor" stroke-width="4" stroke-dasharray="283" stroke-dashoffset="283" stroke-linecap="round" fill="transparent" r="45" cx="50" cy="50"></circle>
        </svg>
        <i data-lucide="arrow-up" class="w-6 h-6 relative z-10"></i>
    </button>
"""

for filename in os.listdir('.'):
    if filename.endswith('.html'):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove old button if exists
        if 'id="back-to-top"' in content:
            content = re.sub(r'<!-- Back to Top Button -->.*?<i data-lucide="arrow-up" class="w-6 h-6"></i>\s*</button>', '', content, flags=re.DOTALL)
            
        if '</body>' in content:
            new_content = content.replace('</body>', button_html + '</body>')
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated {filename}")
