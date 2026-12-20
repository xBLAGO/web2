/* Typeset the existing website illustration and wordmark for link previews.
 * Optional, run with Node, Inkscape 1.4, DejaVu Sans, Noto Serif and Noto Serif
 * Devanagari. GitHub Pages serves the three pre-rendered PNGs directly.
 */
const { execFileSync } = require('node:child_process');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const images = join(__dirname, '..', 'img');
const bicycle = readFileSync(join(images, 'bicycle.svg'), 'base64');
const headings = {
  ru: ['Помощь', 'начинается', 'с разговора.'],
  en: ['Help begins', 'with a', 'conversation.'],
  hi: ['एक-दूसरे', 'की मदद।'],
};

for (const [lang, heading] of Object.entries(headings)) {
  const size = lang === 'hi' ? 86 : 72;
  const lines = heading.map((text, i) =>
    '<text x="72" y="' + ((lang === 'hi' ? 300 : 251) + i * (size + 10)) + '">' + text + '</text>'
  ).join('');
  const layout = '<svg width="1200" height="630" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">' +
    '<rect width="1200" height="630" fill="#f6f2e9"/>' +
    '<g fill="#193f32" font-family="DejaVu Sans">' +
    '<text x="72" y="106" fill="#b94b2c" font-size="49">✳</text>' +
    '<text x="129" y="104" font-size="32" font-weight="bold">БЛАГО</text>' +
    '<text x="270" y="104" font-size="18" letter-spacing="3">BLAGO</text>' +
    '<g font-family="' + (lang === 'hi' ? 'Noto Serif Devanagari' : 'Noto Serif') + '" font-size="' + size + '" letter-spacing="' + (lang === 'hi' ? '0' : '-3') + '">' +
    lines + '</g><text x="78" y="551" font-size="23" letter-spacing="1">xblago.space</text></g>' +
    '<path d="M626 546 V320 a255 255 0 0 1 510 0 V546 q0 10 -10 10 H636 q-10 0 -10 -10" fill="#e4e9da"/>' +
    '<image x="611" y="150" width="540" height="391" transform="rotate(-4 881 345)" xlink:href="data:image/svg+xml;base64,' + bicycle + '"/>' +
    '</svg>';
  execFileSync('inkscape', ['--pipe', '--export-type=png', '--export-filename=' + join(images, 'share-' + lang + '.png')], { input: layout });
}
