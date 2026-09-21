export function formatChartValue(value,percent=false) {
  return percent?((value/10000-1)*100).toFixed(1)+'%':new Intl.NumberFormat('en-IN',{style:'currency',currency:'INR',maximumFractionDigits:2}).format(value);
}
export function mountComparisonChart(host, result, colors, options={}) {
  const ns='http://www.w3.org/2000/svg';
  const percent=options.valueMode!=='money',months=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEPT','OCT','NOV','DEC'];
  const dateLabel=(day,full=false)=>percent&&!full?months[Number(day.slice(5,7))-1]+'-'+day.slice(0,4):new Date(day+'T00:00:00Z').toLocaleDateString('en-IN',{timeZone:'UTC',year:'numeric',month:'short',...(full?{day:'numeric'}:{})});
  const svg=document.createElementNS(ns,'svg');
  svg.setAttribute('viewBox','0 0 900 340');svg.setAttribute('role','img');svg.setAttribute('aria-label',(percent?'Return percentage':'Investment value in rupees')+' over time. Use left and right arrow keys to inspect values.');svg.setAttribute('tabindex','0');
  svg.style.height='auto';svg.style.display='block';
  host.style.position='relative';host.append(svg);
  const add=(tag,attributes,parent=svg,text)=>{const element=document.createElementNS(ns,tag);Object.entries(attributes).forEach(([k,v])=>element.setAttribute(k,String(v)));if(text!==undefined)element.textContent=text;parent.append(element);return element};
  const left=110,right=870,top=25,bottom=280;
  const times=result.dates.map(d=>Date.parse(d));
  let low=Infinity,high=-Infinity;result.rows.forEach(r=>r.growth.forEach(v=>{low=Math.min(low,v);high=Math.max(high,v)}));
  const pad=Math.max((high-low)*.08,1);low=Math.max(0,low-pad);high+=pad;
  const x=t=>left+(t-times[0])/(times.at(-1)-times[0])*(right-left);
  const y=v=>bottom-(v-low)/(high-low)*(bottom-top);
  for(let i=0;i<=4;i++){
    const value=low+(high-low)*i/4,yy=y(value);
    add('line',{x1:left,x2:right,y1:yy,y2:yy,stroke:'#dbe3dc'});
    add('text',{x:left-12,y:yy+4,'text-anchor':'end',fill:'#61746a','font-size':12},svg,percent?formatChartValue(value,true):'₹'+Math.round(value).toLocaleString('en-IN'));
  }
  for(let i=0;i<=4;i++){
    const time=times[0]+(times.at(-1)-times[0])*i/4,xx=x(time);
    add('line',{x1:xx,x2:xx,y1:bottom,y2:bottom+5,stroke:'#61746a'});
    const day=new Date(time).toISOString().slice(0,10);
    add('text',{x:xx,y:bottom+24,'text-anchor':i===0?'start':i===4?'end':'middle',fill:'#61746a','font-size':12},svg,dateLabel(day,result.days<180));
  }
  add('text',{x:left,y:15,fill:'#61746a','font-size':12},svg,percent?'Return (%)':'Investment value (₹)');
  add('text',{x:(left+right)/2,y:330,'text-anchor':'middle',fill:'#61746a','font-size':12},svg,'Date');
  result.rows.forEach((r,i)=>add('polyline',{points:r.growth.map((v,j)=>x(times[j])+','+y(v)).join(' '),fill:'none',stroke:colors[i],'stroke-width':2}));
  const marker=add('g',{visibility:'hidden'});
  const guide=add('line',{y1:top,y2:bottom,stroke:'#61746a','stroke-dasharray':'4 4'},marker);
  const dots=result.rows.map((r,i)=>add('circle',{r:4,fill:colors[i],stroke:'white','stroke-width':2},marker));
  const tooltip=document.createElement('div');tooltip.className='chart-tooltip';tooltip.hidden=true;tooltip.setAttribute('role','status');host.append(tooltip);
  let index=0;
  function show(next){
    index=Math.max(0,Math.min(times.length-1,next));const xx=x(times[index]);marker.setAttribute('visibility','visible');guide.setAttribute('x1',xx);guide.setAttribute('x2',xx);
    tooltip.replaceChildren();const title=document.createElement('strong');title.textContent=dateLabel(result.dates[index],true);tooltip.append(title);
    result.rows.forEach((r,i)=>{dots[i].setAttribute('cx',xx);dots[i].setAttribute('cy',y(r.growth[index]));const line=document.createElement('div');line.style.borderLeft='3px solid '+colors[i];line.textContent=r.name+' · '+(r.plan||'')+' ['+r.code+']: '+formatChartValue(r.growth[index],percent);tooltip.append(line)});
    tooltip.hidden=false;tooltip.style.left=xx<450?'auto':'12px';tooltip.style.right=xx<450?'12px':'auto';
  }
  svg.addEventListener('pointermove',event=>{
    const matrix=svg.getScreenCTM();if(!matrix)return;
    const point=new DOMPoint(event.clientX,event.clientY).matrixTransform(matrix.inverse());
    if(point.x<left||point.x>right||point.y<top||point.y>bottom){hide();return}
    const target=times[0]+(point.x-left)/(right-left)*(times.at(-1)-times[0]);
    let lo=0,hi=times.length-1;while(lo<hi){const mid=Math.floor((lo+hi)/2);if(times[mid]<target)lo=mid+1;else hi=mid}
    show(lo>0&&target-times[lo-1]<times[lo]-target?lo-1:lo);
  });
  function hide(){marker.setAttribute('visibility','hidden');tooltip.hidden=true}
  svg.addEventListener('pointerleave',hide);svg.addEventListener('blur',hide);svg.addEventListener('focus',()=>show(index));
  svg.addEventListener('keydown',event=>{if(['ArrowLeft','ArrowRight','Home','End'].includes(event.key)){event.preventDefault();show(event.key==='Home'?0:event.key==='End'?times.length-1:index+(event.key==='ArrowRight'?1:-1))}});
}
