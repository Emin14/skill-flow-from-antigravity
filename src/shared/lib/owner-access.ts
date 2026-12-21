import { cookies, headers } from 'next/headers';
import { NO_STORE, hasOwnerSession, ownerConfig } from './owner-session';

export async function ownerIsSignedIn() {
  const jar = await cookies();
  const config = ownerConfig();
  return !!config && hasOwnerSession(config, jar.get(config.cookie)?.value);
}

export async function denyUnauthorizedApi(mutation = false) {
  const responseHeaders = { 'Cache-Control': NO_STORE };
  if (!(await ownerIsSignedIn())) return Response.json({ error: 'Unauthorized' }, { status: 401, headers: responseHeaders });
  if (mutation && (await headers()).get('origin') !== ownerConfig()?.origin) {
    return Response.json({ error: 'Forbidden' }, { status: 403, headers: responseHeaders });
  }
}