/* Local synthetic website acceptance. Fresh profiles; no personal browser state. */
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const { spawn, execFileSync } = require('node:child_process');
const root = path.resolve(__dirname, '..');
const out = path.resolve(process.env.EVIDENCE_DIR || path.join(root, 'test-results', 'evidence'));
const checks = [];
function check(name, ok, actual) {
  checks.push({ name, status: ok ? 'PASS' : 'FAIL', actual });
  assert.ok(ok, name + ': ' + JSON.stringify(actual));
}
async function checkDevanagari(page, selector, name) {
  const cdp = await page.context().newCDPSession(page);
  try {
    await cdp.send('DOM.enable');
    await cdp.send('CSS.enable');
    const { root } = await cdp.send('DOM.getDocument');
    const { nodeId } = await cdp.send('DOM.querySelector', { nodeId: root.nodeId, selector });
    const { fonts } = await cdp.send('CSS.getPlatformFontsForNode', { nodeId });
    check(name, fonts.some(f => f.isCustomFont && f.familyName === 'Noto Sans Devanagari' && f.glyphCount > 0), fonts);
  } finally {
    await cdp.detach();
  }
}
async function server() {
  const child = spawn(process.env.PYTHON || 'python3', ['-u', '-m', 'http.server', '0', '--bind', '127.0.0.1', '--directory', root]);
  const logs = [];
  child.stderr.on('data', b => logs.push(b.toString()));
  const origin = await new Promise((resolve, reject) => {
    let output = '';
    child.stdout.on('data', b => { output += b; const m = output.match(/port (\d+)/); if (m) resolve('http://127.0.0.1:' + m[1]); });
    child.on('error', reject); child.on('exit', code => reject(Error('server exited ' + code)));
    setTimeout(() => reject(Error('server startup timeout')), 10000).unref();
  });
  return { child, origin, logs };
}
async function run() {
  await fs.mkdir(out, { recursive: true });
  const s = await server();
  let browser;
  const source = execFileSync('git', ['rev-parse', 'HEAD'], { cwd: root, encoding: 'utf8' }).trim();
  const dirty = !!execFileSync('git', ['status', '--porcelain'], { cwd: root, encoding: 'utf8' }).trim();
  try {
    browser = await chromium.launch({ executablePath: process.env.CHROME_EXECUTABLE || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
    const pages = [];
    for (const [name, width, height] of [['desktop', 1440, 1000], ['mobile', 360, 800]]) {
      const context = await browser.newContext({ viewport: { width, height }, reducedMotion: 'reduce', deviceScaleFactor: 1 });
      const page = await context.newPage();
      const requests = [], errors = [];
      page.on('request', r => requests.push({ url: r.url(), method: r.method(), body: r.postData() }));
      page.on('pageerror', e => errors.push(e.message));
      await page.goto(s.origin + '/');
      await page.evaluate(() => document.fonts.ready);
      await page.waitForLoadState('networkidle');
      await checkDevanagari(page, '.languages a[lang="hi"]', name + '_hindi_switch_font');
      check(name + '_russian_primary', await page.locator('html').getAttribute('lang') === 'ru', 'ru');
      const globe = await page.locator('img.planet').evaluate(el => el.complete && el.naturalWidth > 0);
      check(name + '_globe_loaded', globe, globe);
      const mission = page.getByRole('link', { name: 'О замысле', exact: true });
      const missionBox = await mission.boundingBox();
      check(name + '_vision_visible_first_screen', missionBox.y >= 0 && missionBox.y + missionBox.height <= height, missionBox);
      const cta = page.getByRole('link', { name: 'Посмотреть, как это работает' });
      const box = await cta.boundingBox();
      check(name + '_start_visible_first_screen', box.y + box.height <= height && box.y >= 0, box);
      check(name + '_no_horizontal_scroll', await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), width);
      await page.screenshot({ path: path.join(out, name + '-hero.png') });
      await page.keyboard.press('Tab');
      check(name + '_keyboard_skip', await page.locator('.skip-link').evaluate(el => document.activeElement === el), 'skip link focused');
      const outline = await page.locator('.skip-link').evaluate(el => ({ style: getComputedStyle(el).outlineStyle, width: getComputedStyle(el).outlineWidth }));
      check(name + '_visible_focus', outline.style !== 'none' && parseFloat(outline.width) >= 3, outline);
      await cta.click();
      const demo = page.locator('[data-demo]');
      check(name + '_fictional_notice', await page.getByText('Демонстрация на вымышленном примере. Сообщения никому не отправляются.', { exact: true }).isVisible(), true);
      check(name + '_private_conversation', (await demo.locator('.bubble.person').first().innerText()).includes('Хочу починить велосипед дочери. Цепь всё время слетает.'), true);
      const start = requests.length;
      await demo.locator('[data-action=preview]').click();
      const expected = await demo.getAttribute('data-default-text');
      const preview = demo.locator('[data-preview-text]');
      check(name + '_original_preview', await preview.textContent() === expected, await preview.textContent());
      check(name + '_audience_unambiguous', await demo.locator('[data-panel=preview] .audience').innerText() === 'Только соседи', 'Только соседи');
      await demo.screenshot({ path: path.join(out, name + '-demo-preview.png') });
      await demo.locator('[data-action=confirm]').focus();
      await page.keyboard.press('Enter');
      check(name + '_original_exact_final', await demo.locator('[data-final-text]').textContent() === expected, await demo.locator('[data-final-text]').textContent());
      check(name + '_voluntary_reply', (await demo.locator('.reply-example p').innerText()).includes('Могу посмотреть цепь в субботу'), true);
      await demo.screenshot({ path: path.join(out, name + '-demo-final.png') });
      await demo.locator('[data-action=reset]').click();
      check(name + '_first_reset', await demo.locator('[data-final-text]').textContent() === '' && await demo.locator('textarea').inputValue() === '', true);
      await demo.locator('[data-action=preview]').click();
      await demo.locator('[data-action=edit]').click();
      const input = demo.locator('textarea');
      await input.fill('  \n ');
      check(name + '_empty_text_blocked', await demo.locator('[data-action=save]').isDisabled(), true);
      await demo.locator('[data-action=confirm]').evaluate(el => el.click()); // separate stale-control negative, not a human click.
      check(name + '_old_confirmation_invalid_while_editing', !(await demo.locator('[data-panel=confirmed]').isVisible()), true);
      const custom = 'Помогите, пожалуйста, поправить цепь велосипеда.\nХочу научиться делать это сам.';
      await input.fill(custom);
      await demo.locator('[data-action=save]').click();
      check(name + '_custom_full_preview', await preview.textContent() === custom, await preview.textContent());
      check(name + '_still_private_before_confirm', !(await demo.locator('[data-panel=confirmed]').isVisible()), true);
      await demo.locator('[data-action=confirm]').click();
      check(name + '_custom_exact_final', await demo.locator('[data-final-text]').textContent() === custom, await demo.locator('[data-final-text]').textContent());
      await demo.screenshot({ path: path.join(out, name + '-custom-final.png') });
      await demo.getByRole('link', { name: 'Узнать о проекте', exact: true }).click();
      check(name + '_about_anchor', new URL(page.url()).hash === '#about', page.url());
      await demo.locator('[data-action=reset]').click();
      check(name + '_complete_reset_no_custom_dom', !(await page.content()).includes(custom) && await input.inputValue() === '' && await demo.locator('[data-final-text]').textContent() === '', true);
      const marker = 'SYNTHETIC_WEB2_PRIVATE_20261214 <img src="https://example.invalid/leak" onerror="window.leaked=true">';
      await demo.locator('[data-action=preview]').click();
      await demo.locator('[data-action=edit]').click();
      await input.fill(marker);
      await demo.locator('[data-action=save]').click();
      await demo.locator('[data-action=confirm]').click();
      check(name + '_unsafe_markup_is_only_text', await demo.locator('[data-final-text]').textContent() === marker && await demo.locator('[data-final-text] img').count() === 0 && !(await page.evaluate(() => window.leaked)), true);
      const storage = await page.evaluate(async () => ({ local: Object.keys(localStorage), session: Object.keys(sessionStorage), cookie: document.cookie, databases: indexedDB.databases ? await indexedDB.databases() : [], caches: await caches.keys(), serviceWorkers: (await navigator.serviceWorker.getRegistrations()).length, name: window.name }));
      check(name + '_no_browser_persistence', !storage.local.length && !storage.session.length && !storage.cookie && !storage.databases.length && !storage.caches.length && storage.serviceWorkers === 0 && storage.name === '', storage);
      check(name + '_no_user_text_in_url', !page.url().includes('SYNTHETIC') && new URL(page.url()).search === '', page.url());
      check(name + '_no_interaction_data_requests', requests.slice(start).every(r => new URL(r.url).pathname === '/favicon.png' && new URL(r.url).search === '' && r.method === 'GET' && !r.body), requests.slice(start));
      check(name + '_typed_marker_absent_from_requests', !JSON.stringify(requests).includes('SYNTHETIC_WEB2_PRIVATE'), true);
      check(name + '_only_local_initial_resources', requests.every(r => new URL(r.url).origin === s.origin && r.method === 'GET'), requests);
      await demo.locator('[data-action=reset]').click();
      check(name + '_marker_cleared_on_reset', !(await page.content()).includes('SYNTHETIC_WEB2_PRIVATE') && await input.inputValue() === '', true);
      await demo.locator('[data-action=preview]').click();
      check(name + '_reset_restores_default_request', await preview.textContent() === expected, await preview.textContent());
      await page.reload();
      check(name + '_reload_starts_fresh', await demo.locator('[data-panel=conversation]').isVisible() && await input.inputValue() === '', true);
      const cdp = await context.newCDPSession(page);
      await cdp.send('Page.setFontSizes', { fontSizes: { standard: 32 } });
      await page.reload(); await page.evaluate(() => document.fonts.ready);
      check(name + '_200percent_browser_font', await page.evaluate(() => parseFloat(getComputedStyle(document.documentElement).fontSize)) >= 32, await page.evaluate(() => getComputedStyle(document.documentElement).fontSize));
      check(name + '_200percent_no_horizontal_scroll', await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), await page.evaluate(() => ({ scroll: document.documentElement.scrollWidth, viewport: innerWidth })));
      await page.screenshot({ path: path.join(out, name + '-large-font.png'), fullPage: true });
      check(name + '_no_runtime_errors', errors.length === 0, errors);
      pages.push({ name, width, height, requests });
      await context.close();
    }
    // All retained and new routes, responsive layout and functional language targets.
    const context = await browser.newContext({ viewport: { width: 360, height: 800 }, reducedMotion: 'reduce' });
    const page = await context.newPage();
    const routePaths = JSON.parse(execFileSync('python3', ['-c', 'import tools.build_site as b,json; print(json.dumps(list(b.ROUTES)))'], { cwd: root, encoding: 'utf8' }));
    for (const route of routePaths) {
      const response = await page.goto(s.origin + '/' + route);
      await page.evaluate(() => document.fonts.ready);
      if (route === 'in/index.html') {
        await checkDevanagari(page, 'main h1', 'hindi_heading_font');
        await checkDevanagari(page, 'main .lead', 'hindi_text_font');
        await page.screenshot({ path: path.join(out, 'mobile-hindi.png') });
      }
      check('route_' + route, response.status() === 200 && await page.locator('h1').count() === 1, { status: response.status(), title: await page.title() });
      check('width_' + route, await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), await page.evaluate(() => document.documentElement.scrollWidth));
      const langLinks = await page.locator('.languages a').evaluateAll(links => links.map(a => ({ href: a.href, lang: a.lang })));
      for (const link of langLinks) {
        const target = await context.request.get(link.href);
        const html = await target.text();
        check('language_' + route + '_' + link.lang, target.status() === 200 && html.includes('<html lang="' + link.lang + '">'), { status: target.status(), href: link.href });
      }
    }
    await page.goto(s.origin + '/en/');
    await page.locator('[data-action=preview]').click();
    const eng = await page.locator('[data-preview-text]').textContent();
    await page.locator('[data-action=confirm]').click();
    check('english_demo_exact', await page.locator('[data-final-text]').textContent() === eng, eng);
    await page.goto(s.origin + '/');
    const csp = await page.evaluate(async () => { try { await fetch('/privacy-probe', { method: 'POST', body: 'NON_USER_CSP_TEST' }); return false; } catch { return true; } });
    check('CSP_blocks_even_same_origin_data_submission', csp, true);
    await context.close();
    // Crawl the actual sitemap without JavaScript, including language variants.
    const crawler = await browser.newContext({ javaScriptEnabled: false, viewport: { width: 360, height: 800 } });
    const plain = await crawler.newPage();
    const paths = [];
    plain.on('request', request => paths.push(request.url()));
    const sitemap = await (await crawler.request.get(s.origin + '/sitemap.xml')).text();
    const urls = Array.from(sitemap.matchAll(/<loc>([^<]+)<\/loc>/g), m => m[1]);
    check('sitemap_has_twelve_unique_pages', urls.length === 12 && new Set(urls).size === 12, urls);
    for (const url of urls) {
      const path = new URL(url).pathname;
      const response = await plain.goto(s.origin + path);
      check('static_content_' + path, response.status() === 200 && await plain.locator('main h1').isVisible()
        && (await plain.locator('main').innerText()).trim().length > 120, response.status());
      const canonical = await plain.locator('head link[rel=canonical]').getAttribute('href');
      const data = JSON.parse(await plain.locator('head script[type="application/ld+json"]').textContent());
      check('static_identity_' + path, canonical === url && data['@graph'].some(item => item['@id'] === url + '#webpage'
        && item.url === url) && await plain.locator('head link[hreflang]').count() === 4, canonical);
      const headlines = { '/': 'Мы все соседи на Земле.', '/en/': 'We are all neighbours on Earth.', '/in/': 'हम सब इस धरती पर पड़ोसी हैं।' };
      if (headlines[path]) {
        const headline = (await plain.locator('main h1').innerText()).replace(/\s+/g, ' ').trim();
        check('global_mission_' + path, headline === headlines[path], headline);
      }
      if (path.endsWith('_description/')) {
        const feedback = plain.locator('#feedback');
        check('public_discussion_' + path, await feedback.locator('a').isVisible() && await feedback.locator('p').isVisible(), path);
      }
    }
    check('crawler_resources_local', paths.every(url => new URL(url).origin === s.origin), paths);
    for (const file of ['robots.txt', 'llms.txt', 'img/share-ru.png', 'img/share-en.png', 'img/share-hi.png']) {
      const resource = await crawler.request.get(s.origin + '/' + file);
      check('static_asset_' + file, resource.status() === 200 && (await resource.body()).length > 0, resource.status());
    }
    // Pages serves 404.html at the originally requested, possibly nested address.
    await plain.route('**/missing/nested/page', route => route.fulfill({
      path: path.join(root, '404.html'), contentType: 'text/html', status: 404,
    }));
    await plain.goto(s.origin + '/missing/nested/page');
    const recovery = await plain.locator('a.brand').getAttribute('href');
    check('nested_404_recovers_to_root', recovery === '/' && (await plain.locator('meta[name=robots]').getAttribute('content')).includes('noindex'), recovery);
    await crawler.close();
    const result = { status: 'PASS', source_sha: source, worktree_dirty: dirty, browser: await browser.version(), platform: process.platform, physical_phone: 'NOT EXECUTED; 360px viewport', checks, views: pages, notes: ['Fresh independent browser profiles. No user profile/cookies imported.', 'UI equality tested; scripted demonstration, no real sending/LLM.', 'Same-origin CSP POST negative is separate from no-data-request interaction checks (browser favicon revalidation is recorded separately).'] };
    await fs.writeFile(path.join(out, 'browser-results.json'), JSON.stringify(result, null, 2) + '\n');
    console.log(JSON.stringify({ status: result.status, checks: checks.length, browser: result.browser, source_sha: source, dirty, evidence: out }));
  } catch (error) {
    await fs.writeFile(path.join(out, 'browser-results.json'), JSON.stringify({ status: 'FAIL', source_sha: source, worktree_dirty: dirty, checks, error: error.stack }, null, 2) + '\n');
    throw error;
  } finally {
    if (browser) await browser.close();
    s.child.kill('SIGTERM');
    await fs.writeFile(path.join(out, 'server-request-paths.log'), s.logs.join(''));
  }
}
run().catch(error => { console.error(error.stack); process.exitCode = 1; });
