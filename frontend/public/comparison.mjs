// Compare only observed dates shared by every selected fund. Never forward-fill.
export function compareSeries(funds, period='all') {
  if (funds.length < 2 || funds.length > 4) return {error:'Select two to four funds.'};
  if (funds.some(f => !/\b(growth|cumulative)\b/i.test(f.option || '') || /\b(idcw|dividend)\b/i.test(f.option || ''))) return {error:'Performance comparison requires Growth/Cumulative options. IDCW needs distribution-adjusted history.'};
  const maps=funds.map(f=>new Map(f.nav.map(n=>[n.date,n.value])));
  let dates=[...maps[0].keys()].filter(d=>maps.every(m=>m.has(d))).sort();
  if(dates.length<2) return {error:'Not enough shared NAV dates yet. Try again after more history has downloaded.'};
  if(period!=='all') {
    const months={'1m':1,'6m':6,'1y':12,'3y':36,'5y':60,'10y':120}[period];
    if(!months) return {error:'Unknown comparison period.'};
    const endDate=new Date(dates.at(-1)+'T00:00:00Z');
    const target=new Date(Date.UTC(endDate.getUTCFullYear(),endDate.getUTCMonth()-months,1));
    const lastDay=new Date(Date.UTC(target.getUTCFullYear(),target.getUTCMonth()+1,0)).getUTCDate();
    target.setUTCDate(Math.min(endDate.getUTCDate(),lastDay));
    const cutoff=target.toISOString().slice(0,10);
    const earliest=new Date(target.getTime()-40*86400000).toISOString().slice(0,10);
    const startDate=dates.filter(d=>d<=cutoff&&d>=earliest).at(-1);
    if(!startDate) return {error:'Insufficient shared history for this period. Choose a shorter period or wait for more data to download.'};
    dates=dates.filter(d=>d>=startDate);
  }
  const start=dates[0],end=dates.at(-1),days=(Date.parse(end)-Date.parse(start))/86400000;
  const rows=funds.map((f,i)=>{
    const values=dates.map(d=>maps[i].get(d));
    const growth=values.map(v=>10000*v/values[0]);
    let peak=values[0],drawdown=0;
    values.forEach(v=>{peak=Math.max(peak,v);drawdown=Math.min(drawdown,v/peak-1)});
    const total=values.at(-1)/values[0]-1;
    return {code:f.code,name:f.name,plan:f.plan,option:f.option,growth,total,cagr:days>=365?Math.pow(1+total,365.25/days)-1:null,drawdown};
  });
  return {dates,start,end,days,rows,mixed:new Set(funds.map(f=>f.category_display||f.category)).size>1||new Set(funds.map(f=>f.plan)).size>1};
}
