import test from 'node:test';
import assert from 'node:assert/strict';
import {fundFacts} from '../public/fund-facts.mjs';

test('fund facts distinguish India today from an older NAV and retain TER precision', () => {
  const now = new Date('2026-10-05T20:00:00Z');
  const fund = {nav:[{date:'2026-10-05',value:123.4567}],expense_ratio:{value:0.0065,as_of:'2026-09-30'}};
  const facts = fundFacts(fund,now);
  assert.equal(facts[0][0],'Latest published NAV');
  assert.match(facts[0][1],/123\.4567/);
  assert.match(facts[0][2],/05 Oct 2026/);
  assert.equal(facts[1][1],'0.65% p.a.');
  fund.nav[0].date = '2026-10-06';
  assert.equal(fundFacts(fund,now)[0][0],'Today’s NAV');
  assert.equal(fundFacts({},now)[1][1],'Unavailable');
  fund.expense_ratio.value = 0;
  assert.equal(fundFacts(fund,now)[1][1],'0.00% p.a.');
});
