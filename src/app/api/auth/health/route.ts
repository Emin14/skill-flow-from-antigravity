import { NO_STORE, ownerConfig } from '@/shared/lib/owner-session';

export const dynamic = 'force-dynamic';

export function GET() {
  return new Response(null, { status: ownerConfig() ? 200 : 503, headers: { 'Cache-Control': NO_STORE } });
}