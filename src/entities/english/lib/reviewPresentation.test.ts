import assert from 'node:assert/strict';
import { isFreshRetryStatus } from './reviewPresentation';

assert.equal(isFreshRetryStatus('LEARNING'), true);
assert.equal(isFreshRetryStatus('REVIEW'), false);
assert.equal(isFreshRetryStatus('MASTERED'), false);
assert.equal(isFreshRetryStatus('NEW'), false);
assert.equal(isFreshRetryStatus(undefined), false);
