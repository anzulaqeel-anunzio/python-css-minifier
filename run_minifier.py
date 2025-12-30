# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
import sys
import os

# Add current dir to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from minifier.core import CssMinifier

def main():
    parser = argparse.ArgumentParser(description="CSS Minifier")
    parser.add_argument("file", help="Input CSS file")
    parser.add_argument("--output", "-o", help="Output CSS file")

    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"Error: File '{args.file}' not found.")
        sys.exit(1)

    try:
        with open(args.file, 'r', encoding='utf-8') as f:
            css_content = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)

    minified_css = CssMinifier.minify(css_content)

    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(minified_css)
            print(f"Minified CSS saved to {args.output}")
            
            # Show savings
            orig_size = len(css_content)
            new_size = len(minified_css)
            savings = 100 * (orig_size - new_size) / orig_size if orig_size > 0 else 0
            print(f"Compressed by {savings:.2f}% ({orig_size} -> {new_size} bytes)")
            
        except Exception as e:
            print(f"Error writing output: {e}")
            sys.exit(1)
    else:
        print(minified_css)

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
