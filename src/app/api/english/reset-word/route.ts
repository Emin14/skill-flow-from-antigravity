import { denyUnauthorizedApi } from '@/shared/lib/owner-access';
import { NextResponse } from 'next/server';
import { prisma } from '@/shared/lib/prisma';

export const dynamic = 'force-dynamic';

/**
 * Make one word indistinguishable from a word that has never been studied.
 * Progress and review history are both removed so it can re-enter the NEW pool.
 */
export async function POST(req: Request) {
  const denial = await denyUnauthorizedApi(true);
  if (denial) return denial;
  try {
    const body = await req.json().catch(() => null);
    const wordId = typeof body?.wordId === 'string' ? body.wordId.trim() : '';

    if (!wordId) {
      return NextResponse.json({ error: 'wordId is required' }, { status: 400 });
    }

    const result = await prisma.$transaction(async (tx) => {
      const deletedLogs = await tx.englishWordReviewLog.deleteMany({ where: { wordId } });
      const deletedProgress = await tx.englishWordProgress.deleteMany({ where: { wordId } });
      return {
        deletedLogs: deletedLogs.count,
        deletedProgress: deletedProgress.count,
      };
    });

    return NextResponse.json({ success: true, wordId, ...result });
  } catch (error) {
    console.error('Error resetting English word:', error);
    return NextResponse.json({ error: 'Failed to reset word' }, { status: 500 });
  }
}
