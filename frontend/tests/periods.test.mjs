import test from 'node:test';
import assert from 'node:assert/strict';
import {compareSeries} from '../public/comparison.mjs';
function pair(dates){return ['a','b'].map(code=>({code,name:code,option:'Growth',nav:dates.map((date,i)=>({date,value:100+i*10}))}))}
for(const [period,start] of [['1m','2026-02-19'],['6m','2025-09-19'],['1y','2025-03-19'],['3y','2023-03-19'],['5y','2021-03-19'],['10y','2016-03-19']]){
 test(period+' uses the correct start and rebases to 10000',()=>{const r=compareSeries(pair(['2015-01-01',start,'2026-03-19']),period);assert.equal(r.start,start);assert.equal(r.rows[0].growth[0],10000)});
}
test('insufficient history does not shorten the requested period',()=>assert.match(compareSeries(pair(['2025-01-01','2026-03-19']),'5y').error,/Insufficient/));
test('leap-year anniversary clamps to February 28',()=>assert.equal(compareSeries(pair(['2023-02-28','2024-02-29']),'1y').start,'2023-02-28'));
test('allows preceding trading date within seven days',()=>assert.equal(compareSeries(pair(['2024-03-15','2025-03-16']),'1y').start,'2024-03-15'));
test('allows the preceding month-end for monthly benchmarks',()=>assert.equal(compareSeries(pair(['2025-08-29','2026-09-18']),'1y').start,'2025-08-29'));
