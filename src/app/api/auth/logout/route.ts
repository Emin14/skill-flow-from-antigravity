import { NextResponse } from 'next/server';
import { NO_STORE, ownerConfig } from '@/shared/lib/owner-session';

export function POST(request: Request) {
  const config = ownerConfig();
  const headers = { 'Cache-Control': NO_STORE, 'Clear-Site-Data': '"cache"' };
  if (!config || request.headers.get('origin') !== config.origin) return new Response(null, { status: 403, headers: { 'Cache-Control': NO_STORE } });
  const response = NextResponse.redirect(new URL('/login', config.origin), { status: 303, headers });
  response.cookies.set(config.cookie, '', { httpOnly: true, secure: config.secure, sameSite: 'lax', path: '/', maxAge: 0 });
  return response;
}