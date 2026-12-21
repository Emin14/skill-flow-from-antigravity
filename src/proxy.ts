import { NextResponse, type NextRequest } from 'next/server';
import { NO_STORE, hasOwnerSession, ownerConfig } from '@/shared/lib/owner-session';

const entryPoints = new Set(['/login', '/api/auth/login', '/api/auth/logout', '/api/auth/health']);

export async function proxy(request: NextRequest) {
  const path = request.nextUrl.pathname;
  const config = ownerConfig();
  const allowed = entryPoints.has(path) || (config && await hasOwnerSession(config, request.cookies.get(config.cookie)?.value));
  const response = allowed ? NextResponse.next() : path === '/api' || path.startsWith('/api/')
    ? NextResponse.json({ error: 'Unauthorized' }, { status: 401 })
    : NextResponse.redirect(new URL('/login', config?.origin ?? request.url));
  response.headers.set('Cache-Control', NO_STORE);
  return response;
}

export const config = { matcher: ['/((?!_next/static/|favicon\\.ico$).*)'] };