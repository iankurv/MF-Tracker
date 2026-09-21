import test from 'node:test';
import assert from 'node:assert/strict';
import {formatChartValue} from '../public/comparison-chart.js';

test('formats rebased chart values as percentage return',()=>{
  assert.equal(formatChartValue(10000,true),'0.0%');
  assert.equal(formatChartValue(12500,true),'25.0%');
});
