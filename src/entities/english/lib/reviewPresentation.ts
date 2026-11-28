import { WordStatus } from '../model/types';

/** A forgotten word should use the first-seen presentation on its next session. */
export function isFreshRetryStatus(status: WordStatus | string | undefined): boolean {
  return status === 'LEARNING';
}
