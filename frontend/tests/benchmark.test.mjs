import test from 'node:test';
import assert from 'node:assert/strict';
import {compareSeries} from '../public/comparison.mjs';
test('index and fund values rebase independently and excess return is their difference',()=>{
 const fund={code:'a',option:'Growth',nav:[{date:'2024-01-01',value:100},{date:'2024-07-01',value:120}]};
 const index={code:'index-1',option:'Growth',nav:[{date:'2024-01-01',value:10000},{date:'2024-07-01',value:11000}]};
 const r=compareSeries([fund,index]);
 assert.deepEqual(r.rows[0].growth,[10000,12000]);
 assert.deepEqual(r.rows[1].growth,[10000,11000]);
 assert.ok(Math.abs(r.rows[0].total-r.rows[1].total-.1)<1e-10);
});
