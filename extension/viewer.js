(async function () {
  var titleText = document.getElementById('title-text');
  var loading = document.getElementById('loading');
  var loadLine1 = document.getElementById('load-line-1');
  var loadLine2 = document.getElementById('load-line-2');
  var loadLine3 = document.getElementById('load-line-3');
  var asciiOutput = document.getElementById('ascii-output');
  var resultFooter = document.getElementById('result-footer');

  // Parse text with link markers (\x01href\x02text\x03) into DOM nodes
  function renderWithLinks(container, text) {
    container.textContent = '';
    var i = 0;
    while (i < text.length) {
      var linkStart = text.indexOf('\x01', i);
      if (linkStart === -1) {
        container.appendChild(document.createTextNode(text.slice(i)));
        break;
      }
      // Text before the link
      if (linkStart > i) {
        container.appendChild(document.createTextNode(text.slice(i, linkStart)));
      }
      var hrefEnd = text.indexOf('\x02', linkStart + 1);
      var linkEnd = text.indexOf('\x03', hrefEnd + 1);
      if (hrefEnd === -1 || linkEnd === -1) {
        container.appendChild(document.createTextNode(text.slice(linkStart)));
        break;
      }
      var href = text.slice(linkStart + 1, hrefEnd);
      var linkText = text.slice(hrefEnd + 1, linkEnd);
      var a = document.createElement('a');
      a.href = href;
      a.textContent = linkText;
      a.target = '_blank';
      a.rel = 'noopener';
      container.appendChild(a);
      i = linkEnd + 1;
    }
  }

  setTimeout(function () { loadLine1.textContent = '$ reading page...'; }, 100);
  setTimeout(function () { loadLine2.textContent = '$ extracting text...'; }, 500);

  try {
    var result = await chrome.storage.session.get('asciifiData');
    var data = result.asciifiData;

    if (!data || !data.text) {
      throw new Error('No page data found. Click the ASCIIfi icon on a webpage first.');
    }

    setTimeout(function () {
      loadLine3.textContent = '$ rendering ' + data.url + '...';
    }, 900);

    setTimeout(function () {
      titleText.textContent = 'ASCIIfi \u2014 ' + data.title;
      document.title = 'ASCIIfi \u2014 ' + data.title;
      loading.style.display = 'none';
      renderWithLinks(asciiOutput, data.text);
      resultFooter.style.display = '';
    }, 1300);

  } catch (err) {
    setTimeout(function () {
      loading.style.display = 'none';
      var errEl = document.createElement('span');
      errEl.className = 'error-text';
      errEl.textContent = 'Error: ' + (err.message || 'Something went wrong');
      asciiOutput.appendChild(errEl);
      resultFooter.style.display = '';
    }, 1000);
  }
})();
