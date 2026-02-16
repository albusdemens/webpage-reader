chrome.action.onClicked.addListener(async (tab) => {
  const results = await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    func: () => {
      const clone = document.cloneNode(true);

      // Remove junk elements
      clone.querySelectorAll([
        'script', 'style', 'noscript', 'iframe', 'svg', 'img',
        'nav', 'footer', '[role="navigation"]', '[role="banner"]',
        '[role="complementary"]', '[role="contentinfo"]',
        '[hidden]', '[aria-hidden="true"]',
        '.sidebar', '.nav', '.menu', '.toc', '.navbox', '.mw-jump-link',
        '#mw-navigation', '#mw-panel', '#footer', '#catlinks',
        '.noprint', '.mw-editsection', '.reference', '.reflist',
        '.infobox', '.ambox', '.mbox-small', '.portal',
        '.sistersitebox', '.hatnote'
      ].join(', ')).forEach(el => el.remove());

      // Find main content area
      const main = clone.querySelector(
        'article, main, [role="main"], #mw-content-text, ' +
        '.post-content, .article-content, .entry-content, ' +
        '.post-body, #content'
      ) || clone.body;

      const baseUrl = location.origin;

      // Walk the DOM and produce text with link markers
      function walk(node) {
        let out = '';
        for (const child of node.childNodes) {
          if (child.nodeType === Node.TEXT_NODE) {
            out += child.textContent;
            continue;
          }
          if (child.nodeType !== Node.ELEMENT_NODE) continue;

          const tag = child.tagName.toLowerCase();
          if (['script', 'style', 'noscript', 'svg'].includes(tag)) continue;

          // Links — preserve href
          if (tag === 'a') {
            const linkText = child.textContent.trim();
            if (!linkText) continue;
            let href = child.getAttribute('href') || '';
            if (href.startsWith('/')) href = baseUrl + href;
            if (href.startsWith('#') || !href) {
              out += linkText;
            } else {
              out += '\x01' + href + '\x02' + linkText + '\x03';
            }
            continue;
          }

          if (tag === 'br') { out += '\n'; continue; }

          const isHeading = /^h[1-6]$/.test(tag);
          const isBlock = isHeading || [
            'p', 'div', 'li', 'tr', 'blockquote', 'pre',
            'section', 'article', 'dt', 'dd', 'figcaption'
          ].includes(tag);

          let prefix = '';
          let suffix = '';

          if (isHeading) {
            const level = parseInt(tag[1]);
            const bar = '='.repeat(Math.max(1, 5 - level));
            prefix = '\n\n' + bar + ' ';
            suffix = ' ' + bar + '\n';
          } else if (tag === 'li') {
            prefix = '\n  * ';
          } else if (tag === 'p') {
            prefix = '\n\n';
          } else if (isBlock) {
            prefix = '\n';
          }

          out += prefix + walk(child) + suffix;
        }
        return out;
      }

      let text = walk(main);
      text = text.replace(/\n{2,}/g, '\n').replace(/^[\s\n]+/, '').trim();

      return { text, title: document.title, url: location.href };
    }
  });

  const data = results[0].result;
  await chrome.storage.session.set({ asciifiData: data });
  chrome.tabs.create({ url: chrome.runtime.getURL('viewer.html') });
});
