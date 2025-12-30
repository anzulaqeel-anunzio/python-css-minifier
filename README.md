# CSS Minifier

A zero-dependency tool to compress CSS files by removing whitespace, comments, and unnecessary characters.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Comment Removal**: Strips standard CSS comments `/* ... */`.
*   **Whitespace Optimization**: Removes line breaks, tabs, and extra spaces around delimiters.
*   **Size Reporting**: Shows compression statistics when saving to a file.

## Usage

```bash
python run_minifier.py [file] [options]
```

### Options

*   `--output`, `-o`: Save the result to a CSS file.

### Examples

**1. Minify to Stdout**
```bash
python run_minifier.py style.css
```

**2. Minify and Save**
```bash
python run_minifier.py style.css -o style.min.css
# Output: Compressed by 25.40% (1024 -> 764 bytes)
```

## Requirements

*   Python 3.x

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
