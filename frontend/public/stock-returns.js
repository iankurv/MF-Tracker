const percent = x => (x * 100).toFixed(2) + '%';
const price = x => x == null ? '—' : '₹' + x.toFixed(2);

class StockReturns extends HTMLElement {
  connectedCallback() {
    this.innerHTML = `
      <h3>Best stock returns · Monthly snapshots</h3>
      <div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap">
        <button class="secondary" disabled>← Older</button>
        <select aria-label="Holdings snapshot" disabled></select>
        <button class="secondary" disabled>Newer →</button>
      </div>
      <p role="status"></p>
      <div class="comparison-scroll" style="max-height:380px;overflow:auto"></div>
      <small>NSE closing prices for stocks in the selected disclosure. Full-period price changes exclude dividends and are unadjusted for corporate actions. Actual fund gains depend on trades. Other holdings sections show the latest disclosure.</small>`;
    this.menu = this.querySelector('select');
    [this.older, this.newer] = this.querySelectorAll('button');
    this.older.onclick = () => this.load(this.menu.selectedIndex + 1);
    this.newer.onclick = () => this.load(this.menu.selectedIndex - 1);
    this.menu.onchange = () => this.load(this.menu.selectedIndex);
    this.load(0);
  }

  disconnectedCallback() { this.controller?.abort(); }

  async load(index) {
    const status = this.querySelector('p');
    const box = this.querySelector('.comparison-scroll');
    box.replaceChildren();
    status.textContent = 'Loading stock returns…';
    this.menu.disabled = this.older.disabled = this.newer.disabled = true;
    const date = this.menu.options[index]?.value;
    this.controller = new AbortController();
    try {
      const url = '/api/funds/' + encodeURIComponent(this.getAttribute('code')) + '/stock-returns';
      const response = await fetch(url + (date ? '?snapshot=' + date : ''), {signal:this.controller.signal});
      if (!response.ok) throw Error();
      const data = await response.json();
      this.menu.replaceChildren(...data.dates.map(d => new Option(
        new Date(d).toLocaleDateString('en-IN', {month:'long',year:'numeric',timeZone:'UTC'}), d)));
      this.menu.value = data.snapshot;
      if (data.unavailable) throw Error();
      const rows = data.rows;
      if (!rows.length) {
        status.textContent = 'No identifiable Indian equity positions in this disclosure.';
        return;
      }
      const count = rows.filter(r => r.change != null).length;
      status.textContent = data.start + ' → ' + data.end + ' · Ranked ' + count + ' of ' + rows.length +
        ' stocks by price return. A dash indicates missing prices.';
      const table = document.createElement('table');
      table.className = 'portfolio-table';
      table.innerHTML = '<thead><tr><th>Rank</th><th>Stock</th><th>Monthly return</th><th>Start close</th><th>End close</th><th>Snapshot weight</th></tr></thead>';
      const body = table.createTBody();
      rows.forEach((r,i) => {
        const tr = body.insertRow();
        const change = r.change == null ? '—' : (r.change > 0 ? '+' : '') + percent(r.change);
        for (const value of [r.change == null ? '—' : i+1, r.name, change, price(r.opening), price(r.closing), percent(r.weight)])
          tr.insertCell().textContent = value;
        tr.cells[2].style.fontWeight = '700';
        tr.cells[1].title = r.isin;
      });
      box.append(table);
    } catch(error) {
      if (error.name === 'AbortError') return;
      status.textContent = 'Prices unavailable for this snapshot. ';
      const retry = document.createElement('button');
      retry.textContent = 'Retry';
      retry.onclick = () => this.load(index);
      status.append(retry);
    } finally {
      this.menu.disabled = !this.menu.length;
      this.older.disabled = this.menu.selectedIndex >= this.menu.length - 1;
      this.newer.disabled = this.menu.selectedIndex <= 0;
    }
  }
}
customElements.define('stock-returns', StockReturns);