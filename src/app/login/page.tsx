import type { Metadata } from 'next';
import { redirect } from 'next/navigation';
import { ownerIsSignedIn } from '@/shared/lib/owner-access';
import { ownerConfig } from '@/shared/lib/owner-session';
import styles from './login.module.css';

export const metadata: Metadata = { title: 'Вход · Skill Flow', robots: { index: false, follow: false } };

export default async function LoginPage({ searchParams }: { searchParams: Promise<{ error?: string }> }) {
  if (await ownerIsSignedIn()) redirect('/');
  const config = ownerConfig();
  const error = (await searchParams).error === 'wrong';
  return (
    <main className={styles.screen}>
      <section className={styles.card} aria-labelledby="login-title">
        <h1 id="login-title">Вход в Skill Flow</h1>
        {config ? (
          <form action={`${config.origin}/api/auth/login`} method="post">
            <label htmlFor="owner-password">Пароль</label>
            <input id="owner-password" name="password" type="password" autoComplete="current-password" required maxLength={1024} aria-invalid={error} aria-describedby={error ? 'login-error session-hint' : 'session-hint'} />
            {error && <p id="login-error" role="alert">Неверный пароль.</p>}
            <button type="submit">Войти</button>
            <small id="session-hint">Вход сохранится в этом браузере на 30 дней.</small>
          </form>
        ) : <p>Вход не настроен.</p>}
      </section>
    </main>
  );
}