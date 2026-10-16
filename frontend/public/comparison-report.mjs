const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const num=v=>v==null?'Unavailable':Number(v).toFixed(2);
const pct=v=>v==null?'Unavailable':num(v*100)+'%';
const label=s=>String(s).replaceAll('_',' ');
const componentNote={consistency:'Rolling benchmark beat frequency and excess returns.',downside_risk:'Sortino, drawdown, downside capture and volatility.',benchmark_adjusted:'Alpha against the provisional category reference.',cost:'TER ranked against comparable peers.',portfolio_stewardship:'Holdings concentration (HHI); this component does not measure manager quality.',tracking:'Tracking difference and tracking error against the category reference.',operational_benchmark_fit:'How close beta is to one.'};
export function citedText(part){
  const chars=Array.from(part.text||'');let end=0,out='';
  for(const c of [...(part.citations||[])].sort((a,b)=>a.start_index-b.start_index)){
    if(!Number.isInteger(c.start_index)||!Number.isInteger(c.end_index)||c.start_index<end||c.end_index<=c.start_index||c.end_index>chars.length)continue;
    let url;try{url=new URL(c.url);if(!['https:','http:'].includes(url.protocol))continue}catch{continue}
    out+=esc(chars.slice(end,c.start_index).join(''))+'<a target="_blank" rel="noopener noreferrer" href="'+esc(url.href)+'" title="'+esc(c.title)+'">'+esc(chars.slice(c.start_index,c.end_index).join(''))+'</a>';end=c.end_index;
  }
  return out+esc(chars.slice(end).join(''));
}
// Keep source offsets intact when formatting so citations still point to their claims.
function textSlice(part,start,end){
  const chars=Array.from(part.text||'');
  return {text:chars.slice(start,end).join(''),citations:(part.citations||[]).filter(c=>Number.isInteger(c.start_index)&&Number.isInteger(c.end_index)&&c.start_index>=0&&c.end_index<=chars.length&&c.end_index>c.start_index&&c.end_index>start&&c.start_index<end).map(c=>({...c,start_index:Math.max(start,c.start_index)-start,end_index:Math.min(end,c.end_index)-start}))};
}
function inlineText(part){
  let out='',end=0;
  for(const m of part.text.matchAll(/\*\*([^*]+)\*\*/g)){
    const start=Array.from(part.text.slice(0,m.index)).length,length=Array.from(m[1]).length;
    out+=citedText(textSlice(part,end,start))+'<strong>'+citedText(textSlice(part,start+2,start+2+length))+'</strong>';end=start+length+4;
  }
  return out+citedText(textSlice(part,end,Array.from(part.text).length));
}
export function narrativeHTML(part){
  let out='',offset=0,list='';
  const closeList=()=>{if(list){out+='</'+list+'>';list=''}};
  for(const line of (part.text||'').split('\n')){
    let heading=line.match(/^\s*(#{1,6})\s+/),bullet=line.match(/^\s*(?:[-*+]\s+|\d+[.)]\s+)/);
    let prefix=(heading||bullet)?.[0]||'';
    if(bullet){const nested=line.slice(prefix.length).match(/^(#{1,6})\s+/);if(nested){heading=nested;prefix+=nested[0];bullet=null}}
    const length=Array.from(line).length;
    const content=inlineText(textSlice(part,offset+Array.from(prefix).length,offset+length));offset+=length+1;
    if(!line.trim()){closeList();continue}
    if(bullet){
      const type=/^\s*\d/.test(line)?'ol':'ul';
      if(list!==type){closeList();list=type;out+='<'+list+'>'}
      out+='<li>'+content+'</li>';
    }else{
      closeList();const tag=heading?'h'+Math.min(5,Math.max(3,heading[1].length+1)):'p';
      out+='<'+tag+'>'+content+'</'+tag+'>';
    }
  }
  closeList();return out;
}
function comparisonIndicators(d){
  const comparable=d.score_comparisons.length>0&&d.score_comparisons.every(p=>p.comparable);
  const freshTER=f=>{const age=(Date.parse(d.as_of)-Date.parse(f.ter.as_of))/86400000;return age>=0&&age<=75};
  const metrics=[
    {title:'Provisional score',higher:true,value:f=>f.score.value,format:v=>num(v)+' / 100',note:'Peer-relative model score; review coverage and component differences.'},
    {title:'Expense ratio',higher:false,value:f=>freshTER(f)?f.ter.value:null,format:v=>pct(v)+' p.a.',note:'Latest disclosures may have different dates. Expenses are already reflected in NAV returns.'},
    {title:'Shared-period CAGR',higher:true,value:f=>d.performance.rows?.find(r=>r.code===f.code)?.cagr,format:pct,note:'Past annualised return over identical dates; not a forecast.'},
    {title:'Shared-period drawdown',higher:true,value:f=>d.performance.rows?.find(r=>r.code===f.code)?.drawdown,format:pct,note:'Less negative means a shallower observed loss from a peak; not future safety.'}
  ];
  return metrics.map(m=>{
    const values=d.funds.map(f=>({code:f.code,name:f.name,value:m.value(f)}));
    const available=comparable&&values.every(v=>Number.isFinite(v.value));
    const best=available?(m.higher?Math.max:Math.min)(...values.map(v=>v.value)):null;
    return {...m,values,available,best,leaders:available?values.filter(v=>m.format(v.value)===m.format(best)):[]};
  });
}
function fundTradeoffs(f,indicators){
  const pros=[],cons=[];
  for(const m of indicators.filter(m=>m.available)){
    const value=m.values.find(v=>v.code===f.code).value;
    const others=m.values.filter(v=>v.code!==f.code&&m.format(v.value)!==m.format(value));
    for(const better of [true,false]){
      const peers=others.filter(v=>((m.higher?value>v.value:value<v.value)===better));
      if(!peers.length)continue;
      const direction=m.title.includes('drawdown')?(better?'Shallower':'Deeper'):(m.higher===better?'Higher':'Lower');
      (better?pros:cons).push(`<li><strong>${direction} ${esc(m.title.toLowerCase())}: ${esc(m.format(value))}</strong> versus ${peers.map(v=>esc(v.name)+' ('+esc(m.format(v.value))+')').join('; ')}.</li>`);
    }
  }
  return `<div class="report-tradeoffs"><section><h5>Pros · relative strengths</h5><ul>${pros.join('')||'<li>No distinct advantage established on the comparable indicators.</li>'}</ul></section><section><h5>Cons · relative trade-offs</h5><ul>${cons.join('')||'<li>No distinct disadvantage established on the comparable indicators. This does not mean the fund is risk-free.</li>'}</ul></section></div>`;
}
export function reportHTML(report){
  const d=report.evidence,ai=report.ai,names=Object.fromEntries(d.funds.map(f=>[f.code,f.name]));
  const pairs=d.score_comparisons.map(p=>{
    const a=names[p.left],b=names[p.right];
    if(!p.comparable)return `<article><h4>${esc(a)} / ${esc(b)}</h4><p>Score ranking withheld: ${p.reasons.map(esc).join('; ')}.</p></article>`;
    const leader=p.score_difference>0?a:b;
    return `<article><h4>${esc(a)} / ${esc(b)}</h4><p>${p.score_difference===0?'The provisional scores are tied.':`${esc(leader)} has a <strong>${num(Math.abs(p.score_difference))}-point higher provisional score</strong>.`}</p><ul>${p.drivers.filter(r=>Math.abs(r.points_difference)>=.005||r.missing_input).map(r=>`<li><strong>${esc(label(r.component))}: ${r.points_difference>=0?'+':''}${num(r.points_difference)} points</strong> for ${esc(a)} relative to ${esc(b)}. ${esc(componentNote[r.component]||'')}${r.missing_input?' An input is unavailable; this difference is not evidence of weaker performance.':''}</li>`).join('')||'<li>No material component difference.</li>'}</ul></article>`;
  }).join('');
  const perf=d.performance;
  const periodRows=perf.rows||[],indicators=comparisonIndicators(d);
  const highlights=indicators.map(m=>`<article class="report-indicator"><h4>${esc(m.title)}</h4><strong>${m.available?esc(m.format(m.best)):'Comparison withheld'}</strong><p>${m.available?(m.leaders.length>1?'Tied: ':'')+m.leaders.map(v=>esc(v.name)).join('; '):'Comparable, current evidence is required for every selected fund.'}</p><small>${esc(m.note)}</small></article>`).join('');
  const cards=d.funds.map(f=>{
    const r=periodRows.find(r=>r.code===f.code);const c=f.score;
    return `<article class="report-fund"><h4>${esc(f.name)}</h4><p>${esc(f.category)} · ${esc(f.plan)} · ${esc(f.option)}</p>${fundTradeoffs(f,indicators)}<details><summary>Key indicators and dates</summary><dl><dt>Provisional score</dt><dd>${num(c.value)} / 100 · ${pct(c.coverage)} evidence coverage</dd><dt>Score date / peers</dt><dd>${esc(c.as_of||'Unavailable')} / ${esc(c.peer_count??'Unavailable')}</dd><dt>Latest NAV date</dt><dd>${esc(f.nav_as_of||'Unavailable')}</dd><dt>Expense ratio</dt><dd>${pct(f.ter.value)} p.a. · ${esc(f.ter.as_of||'No date')}</dd><dt>Shared-period CAGR / drawdown</dt><dd>${pct(r?.cagr)} / ${pct(r?.drawdown)}</dd><dt>Sortino / volatility</dt><dd>${num(f.risk.sortino)} / ${pct(f.risk.standard_deviation)} · stored model history</dd><dt>One-year rolling beat rate</dt><dd>${pct(f.rolling_1y?.beat_rate)} · ${esc(f.rolling_1y?.observations??0)} windows</dd><dt>Top 10 holdings</dt><dd>${pct(f.holdings?.top_10)} · ${esc(f.holdings?.as_of||'No valid snapshot')}</dd></dl></details><details><summary>Score components and data gaps</summary><ul>${c.components.map(r=>`<li>${esc(label(r.key))}: ${pct(r.weight)} weight × ${num(r.percentile)} peer percentile = ${num(r.points)} points</li>`).join('')}</ul><ul>${f.warnings.map(w=>'<li>'+esc(w)+'</li>').join('')}</ul></details></article>`;
  }).join('');
  return `<p class="report-mode">${ai.status==='ready'?'AI commentary + database evidence':'Database analysis · not AI-generated'} · Data read ${esc(d.as_of)}</p><h3>Comparison at a glance</h3><div class="report-indicators">${highlights}</div><p class="report-scope">Relative strengths below apply only to these selected funds. A higher score alone does not establish a better investment for your goal.</p>${ai.status==='ready'?`<h3>AI comparative report</h3><p class="report-scope">AI interpretation may contain errors. Verify claims against the database evidence below before making a decision.</p><p>${esc(ai.model)} · ${esc(ai.generated_at)} · ${ai.web_used?'Web search used':'No web search used'}${ai.cached?' · Reused report for unchanged evidence':''}</p>${ai.web_notice?'<p role="status">'+esc(ai.web_notice)+'</p>':''}<div class="ai-commentary">${ai.parts.map(narrativeHTML).join('')}</div>${ai.web_sources?.length?'<h4>Web sources</h4><ul>'+ai.web_sources.map(s=>'<li><a href="'+esc(s.url)+'" target="_blank" rel="noopener noreferrer">'+esc(s.title||s.url)+'</a> · Retrieved '+esc(s.retrieved_at)+'</li>').join('')+'</ul>':''}`:`<p role="status">${esc(ai.message)}</p>`}<h3>Why the scores differ</h3>${pairs}<h3>Fund-by-fund pros and cons</h3><p>${perf.error?esc(perf.error):`Shared performance window: ${esc(perf.start)} → ${esc(perf.end)} · ${perf.observations} observations`}</p><div class="report-funds">${cards}</div><h3>Portfolio overlap</h3><ul>${d.overlap.map(o=>`<li>${esc(names[o.left])} / ${esc(names[o.right])}: ${o.value==null?esc(o.reason):pct(o.value)+' weighted holdings overlap'}</li>`).join('')}</ul><details><summary>Interpretation and limitations</summary><ul>${d.notes.map(n=>'<li>'+esc(n)+'</li>').join('')}</ul></details>`;
}
export async function mountComparisonReport(container,codes,period){
  container.innerHTML='<h2>Comparison research report</h2><p>Explain the current scores, performance trade-offs and data gaps for these funds.</p><div class="report-controls"><label><input type="checkbox" data-ai> Include AI commentary</label><label><input type="checkbox" data-web disabled> Allow web search when needed</label><button data-generate>Generate report</button></div><p data-config role="status">Checking AI availability…</p><div data-result aria-live="polite"></div>';
  const ai=container.querySelector('[data-ai]'),web=container.querySelector('[data-web]'),button=container.querySelector('[data-generate]'),output=container.querySelector('[data-result]'),status=container.querySelector('[data-config]');
  ai.disabled=true;
  ai.onchange=()=>{web.disabled=!ai.checked;if(!ai.checked)web.checked=false};
  button.onclick=async()=>{
    button.disabled=true;output.textContent='Reading current fund data and preparing the report…';
    try{
      const response=await fetch('/api/comparison/report',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({codes,period,use_ai:ai.checked,web_search:web.checked})});
      if(!response.ok)throw Error('The report could not be prepared. Check the selected funds and try again.');
      const report=await response.json();if(container.isConnected)output.innerHTML=reportHTML(report);
    }catch(e){if(container.isConnected)output.textContent=e.message}
    finally{button.disabled=false}
  };
  try{
    const response=await fetch('/api/comparison/config');if(!response.ok)throw Error();const config=await response.json();
    if(!container.isConnected)return;
    ai.disabled=!config.available;ai.checked=config.available;web.disabled=!config.available||!config.web_available;
    ai.onchange=()=>{web.disabled=!ai.checked||!config.web_available;if(web.disabled)web.checked=false};
    status.textContent=config.available?(config.provider==='gemini'?'Gemini uses the configured Google project’s quota. Use a Free tier project without billing for free usage. Public fund data is sent to Google and may be used to improve its products. Web search uses Tavily’s separate free quota.':'AI sends the selected funds’ public research data to OpenAI. AI and optional web search use separately billed API credits.'):'AI is not configured. Reports use database evidence only. Configure the selected provider’s API key on the server to enable commentary.';
    if(config.web_setup_required)status.textContent+=' To enable web search, add a free TAVILY_API_KEY on the server. Google’s free-search models are unavailable to this account.';
  }catch{status.textContent='AI availability could not be checked. Database analysis remains available.'}
}
