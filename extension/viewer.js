(async function () {
  var titleText = document.getElementById('title-text');
  var loading = document.getElementById('loading');
  var loadLine1 = document.getElementById('load-line-1');
  var loadLine2 = document.getElementById('load-line-2');
  var loadLine3 = document.getElementById('load-line-3');
  var asciiOutput = document.getElementById('ascii-output');
  var resultFooter = document.getElementById('result-footer');

  // Animate loading lines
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
      asciiOutput.textContent = data.text;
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
