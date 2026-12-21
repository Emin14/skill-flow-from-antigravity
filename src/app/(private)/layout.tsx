import { redirect } from 'next/navigation';
import { ownerIsSignedIn } from '@/shared/lib/owner-access';
import { MainLayout } from '@/widgets/layout/ui/MainLayout';

export default async function PrivateLayout({ children }: { children: React.ReactNode }) {
  if (!(await ownerIsSignedIn())) redirect('/login');
  return <MainLayout>{children}</MainLayout>;
}