# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import re

class CssMinifier:
    @staticmethod
    def minify(css_content):
        # 1. Remove comments
        css_content = re.sub(r'/\*.*?\*/', '', css_content, flags=re.DOTALL)
        
        # 2. Add spaces around operators for safety?? No, remove spaces.
        # But be careful with media queries or calcs.
        # Simplest approach:
        # - Collapse whitespace
        
        # Replace newlines and tabs with space
        css_content = re.sub(r'[\r\n\t]+', ' ', css_content)
        
        # Replace multiple spaces with single space
        css_content = re.sub(r'\s+', ' ', css_content)
        
        # Remove spaces around braces and colons
        css_content = re.sub(r'\s*([{:;,])\s*', r'\1', css_content)
        
        # Remove trailing semi-colon in block? } => }` is valid but `;}` is strictly better?
        # Actually `;}` takes more space than `}`.
        css_content = re.sub(r';}', '}', css_content)
        
        return css_content.strip()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
