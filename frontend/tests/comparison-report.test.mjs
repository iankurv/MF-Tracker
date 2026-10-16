import test from 'node:test';
import assert from 'node:assert/strict';
import {citedText,reportHTML} from '../public/comparison-report.mjs';
test('AI text and citation labels are escaped; only safe clickable URLs render',()=>{
 const html=citedText({text:'<script> [1]',citations:[{start_index:9,end_index:12,url:'https://example.com/?x="',title:'<bad>'}]});
 assert.ok(html.includes('&lt;script&gt;'));assert.ok(html.includes('rel="noopener noreferrer"'));assert.ok(html.includes('&lt;bad&gt;'));
 assert.ok(!citedText({text:'click',citations:[{start_index:0,end_index:5,url:'javascript:alert(1)'}]}).includes('<a'));
});
test('fallback is explicitly not AI and incomparable cohorts have no winner',()=>{
 const f=code=>({code,name:'Fund <'+code+'>',score:{components:[],value:null},ter:{},risk:{},warnings:['Missing evidence']});
 const html=reportHTML({ai:{status:'not_configured',message:'No key'},evidence:{as_of:'2026-10-15',funds:[f('1'),f('2')],performance:{error:'No history'},score_comparisons:[{left:'1',right:'2',comparable:false,reasons:['Different cohorts']}],overlap:[],notes:[]}});
 assert.ok(html.includes('not AI-generated'));assert.ok(html.includes('Score ranking withheld'));assert.ok(!html.includes('higher provisional score'));assert.ok(html.includes('&lt;1&gt;'));
});

test('structured narrative renders headings, bullets, emphasis and Unicode citations safely',async()=>{
 const {narrativeHTML}=await import('../public/comparison-report.mjs');
 const text='## Key indicators\n- **Return: 12%** — 😀 source [1]\n- <img src=x onerror=alert(1)>\n\n### Fund A\n1. Check fees\n2. Check dates';
 const start=Array.from(text.slice(0,text.indexOf('[1]'))).length;
 const html=narrativeHTML({text,citations:[{start_index:start,end_index:start+3,url:'https://example.com/source',title:'Official source'}]});
 assert.ok(html.includes('<h3>Key indicators</h3><ul><li><strong>Return: 12%</strong>'));
 assert.ok(html.includes('>[1]</a>'));assert.ok(html.includes('&lt;img'));assert.ok(!html.includes('<img'));
 assert.ok(html.includes('<h4>Fund A</h4><ol><li>Check fees</li><li>Check dates</li></ol>'));
 assert.ok(!narrativeHTML({text:'- **click**',citations:[{start_index:4,end_index:9,url:'javascript:alert(1)'}]}).includes('<a'));
});

test('citations survive bold formatting and line boundaries',async()=>{
 const {narrativeHTML}=await import('../public/comparison-report.mjs');
 const text='**First**\n- second';
 const html=narrativeHTML({text,citations:[{start_index:0,end_index:Array.from(text).length,url:'https://example.com',title:'Evidence'}]});
 assert.ok(html.includes('<strong><a'));assert.ok(html.includes('>First</a></strong>'));
 assert.ok(html.includes('>second</a></li>'));assert.ok(!html.includes('**'));
});

function comparisonFixture(){
 const f=(code,score,ter)=>({code,name:'Fund '+code,category:'Small Cap',plan:'Direct',option:'Growth',score:{value:score,coverage:1,components:[]},ter:{value:ter,as_of:'2026-10-01'},risk:{},warnings:[]});
 return {ai:{status:'disabled',message:'Database analysis'},evidence:{as_of:'2026-10-15',funds:[f('1',80,.008),f('2',70,.006)],performance:{start:'2023-10-15',end:'2026-10-15',observations:700,rows:[{code:'1',cagr:.12,drawdown:-.2},{code:'2',cagr:.15,drawdown:-.25}]},score_comparisons:[{left:'1',right:'2',comparable:true,score_difference:10,drivers:[]}],overlap:[],notes:[]}};
}
test('each fund has evidence-based relative pros and cons with correct directions',()=>{
 const report=comparisonFixture(),before=JSON.stringify(report),html=reportHTML(report);
 assert.ok(html.includes('Comparison at a glance'));
 const cards=html.split('<article class="report-fund">').slice(1);
 assert.equal(cards.length,2);
 assert.ok(cards[0].includes('Higher provisional score: 80.00 / 100'));
 assert.ok(cards[0].includes('Shallower shared-period drawdown: -20.00%'));
 assert.ok(cards[0].includes('Higher expense ratio: 0.80% p.a.'));
 assert.ok(cards[0].includes('Lower shared-period cagr: 12.00%'));
 assert.ok(cards[1].includes('Lower expense ratio: 0.60% p.a.'));
 assert.equal(JSON.stringify(report),before);
});
test('missing, stale and future TER never becomes a cost advantage; ties do not invent differences',()=>{
 for(const change of [{value:null},{as_of:'2021-01-01'},{as_of:'2026-12-01'}]){
  const report=comparisonFixture();Object.assign(report.evidence.funds[1].ter,change);
  const html=reportHTML(report);assert.ok(!html.includes('Lower expense ratio:'));assert.ok(!html.includes('Higher expense ratio:'));
 }
 const report=comparisonFixture();report.evidence.funds[1].ter.value=.008;
 const html=reportHTML(report);assert.ok(html.includes('Tied: Fund 1; Fund 2'));assert.ok(!html.includes('Lower expense ratio:'));
 report.evidence.performance.rows[0].cagr=null;assert.ok(!reportHTML(report).includes('Higher shared-period cagr:'));
});
test('AI ready reports use structured renderer while preserving evidence cards',()=>{
 const report=comparisonFixture();report.ai={status:'ready',parts:[{text:'## Comparative view\n- **Cost matters**'}]};
 const html=reportHTML(report);assert.ok(html.includes('<h3>Comparative view</h3><ul><li><strong>Cost matters</strong>'));
 assert.ok(html.includes('Fund-by-fund pros and cons'));
});


test('AI headings prefixed with list markers still render as headings',async()=>{
 const {narrativeHTML}=await import('../public/comparison-report.mjs');
 assert.equal(narrativeHTML({text:'- #### Pros\n  - **Lower TER**\n- #### Cons\n  - Missing holdings'}),'<h5>Pros</h5><ul><li><strong>Lower TER</strong></li></ul><h5>Cons</h5><ul><li>Missing holdings</li></ul>');
});
