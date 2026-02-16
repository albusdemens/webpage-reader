chrome.action.onClicked.addListener(async (tab) => {
  // Inject content script to extract page text
  const results = await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    func: () => {
      // Remove scripts, styles, and hidden elements for cleaner output
      const clone = document.cloneNode(true);
      clone.querySelectorAll('script, style, noscript, iframe, svg, [hidden], [aria-hidden="true"]').forEach(el => el.remove());

      // Get clean text
      const text = clone.body.innerText;
      return { text, title: document.title, url: location.href };
    }
  });

  const data = results[0].result;

  // Store the data and open the viewer tab
  await chrome.storage.session.set({ asciifiData: data });
  chrome.tabs.create({ url: chrome.runtime.getURL('viewer.html') });
});
