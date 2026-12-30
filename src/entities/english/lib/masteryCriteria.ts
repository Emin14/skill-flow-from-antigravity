const STRONG_RECALL_RATINGS = new Set(['good', 'easy', 'already_know']);

/**
 * A word is mastered after enough spaced repetitions and two recent strong recalls.
 * `already_know` is a strong manual confirmation, so it remains compatible with
 * the next normal good/easy review instead of forcing a temporary demotion.
 * `recentRatings` must be ordered newest first and include the current rating.
 */
export function isMasteredByReviewCriteria(
  repetitions: number,
  intervalDays: number,
  recentRatings: string[],
): boolean {
  if (repetitions < 5 || intervalDays < 14 || recentRatings.length < 2) {
    return false;
  }

  return recentRatings.slice(0, 2).every((rating) => STRONG_RECALL_RATINGS.has(rating));
}
