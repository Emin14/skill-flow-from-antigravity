import assert from 'node:assert/strict';
import { isMasteredByReviewCriteria } from './masteryCriteria';

assert.equal(isMasteredByReviewCriteria(5, 14, ['good', 'easy']), true);
assert.equal(isMasteredByReviewCriteria(5, 13, ['good', 'easy']), false);
assert.equal(isMasteredByReviewCriteria(4, 30, ['good', 'easy']), false);
assert.equal(isMasteredByReviewCriteria(5, 14, ['hard', 'easy']), false);
assert.equal(isMasteredByReviewCriteria(5, 14, ['good', 'hard']), false);
assert.equal(isMasteredByReviewCriteria(5, 14, ['again', 'good']), false);
assert.equal(isMasteredByReviewCriteria(5, 14, ['good', 'good', 'easy']), true);
assert.equal(isMasteredByReviewCriteria(5, 14, ['good', 'already_know']), true);
assert.equal(isMasteredByReviewCriteria(5, 14, ['hard', 'already_know']), false);

console.log('masteryCriteria tests passed');
