import test from 'node:test';
import assert from 'node:assert/strict';
import {historyStatus,jobStatus,primaryJobs} from '../public/sync-status.mjs';
test('an active worker with pending work is not proof of an active download',()=>{
 const data={worker:{active:true},due:2,retry_waiting:0,sources:[{name:'history',running:false}]};
 assert.equal(historyStatus(data),'Waiting for next request');
 data.sources[0].running=true;
 assert.equal(historyStatus(data),'Historical sync running');
 data.sources[0].running=false;data.retry_waiting=2;
 assert.equal(historyStatus(data),'Waiting for fund retry');
});
test('manual and completed setup jobs are secondary unless running',()=>{
 const sources=[{name:'current',mode:'automatic'},{name:'metrics',mode:'manual'},{name:'bootstrap_1m',mode:'setup',setup_complete:true},{name:'bootstrap_5y',mode:'setup',setup_complete:false},{name:'audit',mode:'manual',running:true}];
 assert.deepEqual(primaryJobs(sources).map(s=>s.name),['current','bootstrap_5y','audit']);
 assert.equal(jobStatus(sources[1]),'Manual · not run');
 assert.equal(jobStatus(sources[2]),'Setup complete');
 assert.equal(jobStatus(sources[4]),'Running');
 assert.equal(jobStatus({mode:'manual',error:'bad source'}),'Last attempt failed');
});
