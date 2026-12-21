import { scrypt, timingSafeEqual } from 'node:crypto';
import { NextResponse } from 'next/server';
import { NO_STORE, SESSION_SECONDS, makeOwnerSession, ownerConfig } from '@/shared/lib/owner-session';

const WINDOW_MS = 60_000;
const MAX_ATTEMPTS = 5;
let windowEnd = 0;
let attempts = 0;
let checking = false;

const reply = (status: number, message: string, extra?: Record<string, string>) =>
  new Response(message, { status, headers: { 'Cache-Control': NO_STORE, ...extra } });

export async function POST(request: Request) {
  const config = ownerConfig();
  if (!config) return reply(503, 'Вход не настроен.');
  if (request.headers.get('origin') !== config.origin) return reply(403, 'Forbidden');
  if (request.headers.get('content-type')?.split(';')[0] !== 'application/x-www-form-urlencoded') return reply(415, 'Unsupported Media Type');
  const reader = request.body?.getReader();
  if (!reader) return reply(400, 'Bad Request');
  const buffer = Buffer.alloc(4096);
  let length = 0;
  try {
    for (let part = await reader.read(); !part.done; part = await reader.read()) {
      if (length + part.value.byteLength > buffer.length) {
        void reader.cancel().catch(() => undefined);
        return reply(413, 'Payload Too Large');
      }
      buffer.set(part.value, length);
      length += part.value.byteLength;
    }
  } catch {
    return reply(400, 'Bad Request');
  }
  const password = new URLSearchParams(buffer.subarray(0, length).toString('utf8')).get('password');
  if (!password || Buffer.byteLength(password) > 1024) return reply(400, 'Bad Request');
  const now = Date.now();
  if (checking) return reply(429, 'Повтори попытку через секунду.', { 'Retry-After': '1' });
  if (now >= windowEnd) {
    attempts = 0;
    windowEnd = now + WINDOW_MS;
  }
  if (attempts >= MAX_ATTEMPTS) return reply(429, 'Слишком много попыток. Попробуй через минуту.', { 'Retry-After': String(Math.ceil((windowEnd - now) / 1000)) });
  attempts += 1;
  checking = true;
  try {
    const [salt, expected] = config.hash.split(':').map(value => Buffer.from(value, 'hex'));
    const hash = await new Promise<Buffer>((resolve, reject) => {
      scrypt(password, salt, 32, { N: 2 ** 17, maxmem: 256 * 1024 ** 2 }, (error, key) => error ? reject(error) : resolve(key));
    });
    if (!timingSafeEqual(hash, expected)) {
      return NextResponse.redirect(new URL('/login?error=wrong', config.origin), { status: 303, headers: { 'Cache-Control': NO_STORE } });
    }
    const response = NextResponse.redirect(new URL('/', config.origin), { status: 303, headers: { 'Cache-Control': NO_STORE } });
    response.cookies.set(config.cookie, await makeOwnerSession(config), { httpOnly: true, secure: config.secure, sameSite: 'lax', path: '/', maxAge: SESSION_SECONDS });
    attempts = 0;
    return response;
  } finally {
    checking = false;
  }
}