"""Join src/*.js into app.js and make single.html (inline CSS/JS) for previews."""
from pathlib import Path
d = Path(__file__).parent
parts = ['logic.js', 'boards.js', 'ui.js', 'render.js']
js = '"use strict";\n{\n' + '\n'.join((d / 'src' / p).read_text() for p in parts) + '\n}\n'
(d / 'app.js').write_text(js)
html = (d / 'index.html').read_text()
css = (d / 'style.css').read_text()
single = html.replace('<link rel="stylesheet" href="style.css">', '<style>\n' + css + '</style>').replace('<script src="app.js"></script>', '<script>\n' + js + '</script>')
single = single.replace('</title>', '</title>\n<meta name="claude:search" content="Meshtastic node planner: pick a LoRa region, what the node is for and how to build it, and get a ranked board choice, the band version to buy, a parts list, a solar and battery estimate and a setup checklist. Black, white and red Swiss-style tool page in English and Russian. Also called a Meshtastic hardware picker, board chooser or build configurator.">', 1)
(d / 'single.html').write_text(single)
print('app.js', len(js), 'single.html', len(single))
