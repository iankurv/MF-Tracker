import test from 'node:test';
import assert from 'node:assert/strict';
import {compareSeries} from '../public/comparison.mjs';
const fund=(code,nav)=>({code,name:code,category:'Mid Cap',plan:'Direct',option:'Growth',nav:nav.map(([date,value])=>({date,value}))});
test('aligns mismatched inception dates and rebases independently',()=>{const a=fund('a',[['2020-01-01',50],['2021-01-01',100],['2022-01-01',120]]);const b=fund('b',[['2021-01-01',200],['2022-01-01',180]]);const r=compareSeries([a,b]);assert.equal(r.start,'2021-01-01');assert.deepEqual(r.rows[0].growth,[10000,12000]);assert.deepEqual(r.rows[1].growth,[10000,9000]);assert.ok(Math.abs(r.rows[1].drawdown+.1)<1e-10)});
test('does not invent returns for no overlap',()=>assert.ok(compareSeries([fund('a',[['2021-01-01',100]]),fund('b',[['2022-01-01',100]])]).error));
test('rejects IDCW NAV-only performance',()=>{const a=fund('a',[]);a.option='IDCW';assert.match(compareSeries([a,fund('b',[])]).error,/Growth/)});
test('Cumulative follows Growth performance while mixed IDCW stays excluded',()=>{const a=fund('a',[['2021-01-01',100],['2022-01-01',120]]);a.option='Cumulative';const b={...a,code:'b',option:'Growth'};assert.ok(Math.abs(compareSeries([a,b]).rows[0].total-.2)<1e-10);a.option='Cumulative IDCW';assert.match(compareSeries([a,b]).error,/distribution/)});
test('short periods have total return but no CAGR',()=>{const a=fund('a',[['2022-01-01',100],['2022-02-01',110]]);assert.equal(compareSeries([a,{...a,code:'b'}]).rows[0].cagr,null)});

test('equivalent source category spellings use the canonical display category',()=>{const a=fund('a',[['2021-01-01',100],['2022-01-01',120]]);a.category='Equity Scheme - Small Cap Fund';a.category_display='Small Cap Fund';const b={...a,code:'b',category:'Equity Schemes - Small Cap Fund'};assert.equal(compareSeries([a,b]).mixed,false)});
