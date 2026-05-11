import os

def update_footer(content):
    # Main footer container
    content = content.replace(
        'footer class="bg-slate-950 text-slate-400 py-20 border-t border-slate-800"',
        'footer class="bg-slate-50 dark:bg-slate-950 text-slate-600 dark:text-slate-400 py-20 border-t border-slate-200 dark:border-slate-800 transition-colors"'
    )
    # Typography in footer
    content = content.replace('text-white font-bold mb-6', 'text-slate-900 dark:text-white font-bold mb-6')
    
    # Handle both versions of the hover replacement
    content = content.replace('hover:text-white transition-colors', 'hover:text-primary transition-colors')
    content = content.replace('hover:text-white', 'hover:text-primary transition-colors')
    
    content = content.replace('text-white">ViralGrow', 'text-slate-900 dark:text-white">ViralGrow')
    
    # Newsletter input
    content = content.replace(
        'input type="email" placeholder="Email address" class="bg-slate-900 border border-slate-800 rounded-lg px-4 py-2 text-white focus:outline-none focus:border-primary"',
        'input type="email" placeholder="Email address" class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg px-4 py-2 text-slate-900 dark:text-white focus:outline-none focus:border-primary"'
    )
    
    # Bottom border and duplication fix
    content = content.replace('pt-8 pt-8 border-t border-slate-200', 'pt-8 border-t border-slate-200')
    
    return content

for filename in os.listdir('.'):
    if filename.endswith('.html'):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        new_content = update_footer(content)
        
        if new_content != content:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated {filename}")
