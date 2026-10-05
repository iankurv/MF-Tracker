const escapeHtml=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const when=s=>s?new Date(s).toLocaleString():'Not yet recorded';
const panel=document.getElementById('health-data');
const content=document.createElement('div');
content.id='progress-content';panel.replaceWith(content);
export async function refreshProgress(){
  try {
    const response=await fetch('/api/sync-progress');
    if(!response.ok)throw Error('Unable to read sync progress. Previously displayed information may be stale.');
    const data=await response.json();
    const history=data.sources.find(source=>source.name==='history');
    const waiting=data.due&&data.retry_waiting>=data.due;
    const state=history?.running?'Historical sync running':!data.worker.active?'Worker offline':!data.due?'Queue current':waiting?'Waiting for fund retry':'Historical sync running';
    content.innerHTML=`<div class="progress-card"><h3>Historical data worker</h3><span class="badge">${state}</span><p>${data.due?`${data.due.toLocaleString()} schemes still need history${waiting?' and are waiting for retry':''}.`:'All active schemes have been checked; the next daily NAV refresh is scheduled separately.'}</p><dl><dt>Last historical download</dt><dd>${escapeHtml(when(history?.last_success))}</dd><dt>Next eligible history request</dt><dd>${escapeHtml(when(history?.next_eligible))}</dd><dt>Worker heartbeat</dt><dd>${escapeHtml(when(data.worker.last_seen))}</dd></dl></div><div class="progress-card"><h3>Five-year research coverage</h3><strong>${data.percent}%</strong><progress aria-label="Five-year research coverage" max="100" value="${data.percent}"></progress><p>${data.complete.toLocaleString()} of ${data.total.toLocaleString()} schemes processed · ${data.pending.toLocaleString()} pending · ${data.retry_waiting} waiting to retry</p><small>The one-month AMFI bootstrap is tracked separately and never marks this queue complete.</small></div><div class="source-grid">${data.sources.map(s=>`<article class="progress-card"><h3>${escapeHtml(s.label||s.name)}</h3><span class="badge">${s.running?'Running':s.name==='history'&&data.worker.active&&!data.due?'Queue current':s.cooling_down?'Provider cooldown':s.error?'Last attempt failed':s.last_success?'Last sync succeeded':'Waiting for first sync'}</span><dl><dt>Last successful sync</dt><dd>${escapeHtml(when(s.last_success))}</dd>${s.cursor?`<dt>Next history window</dt><dd>${escapeHtml(s.cursor)}</dd>`:`<dt>Next eligible request</dt><dd>${escapeHtml(when(s.next_eligible))}</dd>`}<dt>Consecutive failures</dt><dd>${s.failures}</dd></dl>${s.error?`<p class="sync-error">${escapeHtml(s.error)}</p>`:''}</article>`).join('')}</div><div class="progress-card"><h3>Recently downloaded</h3>${data.recent.length?'<ul>'+data.recent.map(f=>`<li>${escapeHtml(f.name)} <small>${escapeHtml(f.code)} · ${escapeHtml(when(f.at))}</small></li>`).join('')+'</ul>':'<p>No five-year downloads have completed yet.</p>'}<small>Updated ${escapeHtml(when(data.checked_at))}. Times shown in your local timezone.</small></div>`;
  }catch(error){
    let notice=document.getElementById('progress-error');
    if(!notice){notice=document.createElement('p');notice.id='progress-error';notice.setAttribute('role','alert');content.prepend(notice)}
    notice.textContent=error.message;
  }
}
