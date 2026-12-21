import { SettingsPage } from '@/views/settings/ui/SettingsPage';

export default function SettingsRoute() {
  return (
    <>
      <SettingsPage />
      <form method="post" action="/api/auth/logout" style={{ margin: '1.25rem 0' }}>
        <button type="submit">Выйти из Skill Flow</button>
      </form>
    </>
  );
}
