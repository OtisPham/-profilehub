import { createContext, useContext, useEffect, useState, type ReactNode, useCallback, useMemo } from 'react';
import type { Session, User } from '@supabase/supabase-js';
import { supabase } from '../services/supabase';
import type { UserRole } from '../types/database';
import { provisionOAuthUserProfile } from '../services/oauthProvisioningService';

interface AuthContextType {
  session: Session | null;
  user: User | null;
  userRole: UserRole;
  loading: boolean;
  refreshUserRole: () => Promise<void>;
}

export const createDemoUser = (role: UserRole): User => ({
  id: role === 'recruiter' ? 'demo_recruiter_alpaca' : 'demo_student_22114919',
  email: role === 'recruiter' ? 'recruiter@alpaca.vn' : 'student.bao@hoasen.edu.vn',
  app_metadata: { provider: 'demo' },
  user_metadata: {
    full_name: role === 'recruiter' ? 'Alpaca Talent Acquisition' : 'Phạm Thái Bảo',
    role: role,
  },
  aud: 'authenticated',
  created_at: new Date().toISOString()
} as unknown as User);

const AuthContext = createContext<AuthContextType>({
  session: null,
  user: null,
  userRole: 'student',
  loading: true,
  refreshUserRole: async () => {},
});

export const AuthProvider = ({ children }: { children: ReactNode }) => {
  const [session, setSession] = useState<Session | null>(null);
  const [user, setUser] = useState<User | null>(() => {
    if (typeof window !== 'undefined' && localStorage.getItem('profilehub_demo_mode') === 'true') {
      const demoRole = (localStorage.getItem('profilehub_demo_role') as UserRole) || 'student';
      return createDemoUser(demoRole);
    }
    return null;
  });
  const [userRole, setUserRole] = useState<UserRole>(() => {
    const saved = typeof window !== 'undefined' ? localStorage.getItem('profilehub_demo_role') : null;
    return (saved === 'recruiter' || saved === 'student') ? (saved as UserRole) : 'student';
  });
  const [loading, setLoading] = useState(true);

  const fetchUserRole = useCallback(async (userId: string, metadataRole?: string, currentUser?: User | null) => {
    // Ưu tiên vai trò demo nếu người dùng chủ động chọn thử nghiệm trên giao diện
    const demoRole = typeof window !== 'undefined' ? localStorage.getItem('profilehub_demo_role') : null;
    if (demoRole === 'recruiter' || demoRole === 'student') {
      setUserRole(demoRole as UserRole);
      return;
    }

    try {
      const { data, error } = await supabase
        .from('users')
        .select('role')
        .eq('id', userId)
        .maybeSingle();

      if (!error && data?.role) {
        setUserRole(data.role as UserRole);
      } else {
        // Cơ chế tự phục hồi (Self-healing Provisioning) nếu bảng public.users chưa có bản ghi
        const targetRole: UserRole = (metadataRole as UserRole) || 'student';
        setUserRole(targetRole);
        if (currentUser && !userId.startsWith('demo_')) {
          provisionOAuthUserProfile(currentUser, targetRole).catch(e => console.warn('[AuthProvider] Auto-provisioning fallback error:', e));
        }
      }
    } catch {
      setUserRole((metadataRole as UserRole) || 'student');
    }
  }, []);

  const refreshUserRole = useCallback(async () => {
    if (user?.id) {
      await fetchUserRole(user.id, user.user_metadata?.role, user);
    }
  }, [user, fetchUserRole]);

  useEffect(() => {
    let mounted = true;

    const applyDemoFallback = () => {
      if (!mounted) return;
      const demoRole = (localStorage.getItem('profilehub_demo_role') as UserRole) || 'student';
      const expectedId = demoRole === 'recruiter' ? 'demo_recruiter_alpaca' : 'demo_student_22114919';
      setUser(prev => (prev?.id === expectedId ? prev : createDemoUser(demoRole)));
      setUserRole(prev => (prev === demoRole ? prev : demoRole));
      setLoading(false);
    };

    supabase.auth.getSession().then(({ data: { session } }) => {
      if (!mounted) return;
      setSession(session);
      const currentUser = session?.user ?? null;
      if (!currentUser && typeof window !== 'undefined' && localStorage.getItem('profilehub_demo_mode') === 'true') {
        applyDemoFallback();
        return;
      }
      setUser(prev => {
        if (!currentUser) return null;
        if (prev && prev.id === currentUser.id && prev.email === currentUser.email && prev.updated_at === currentUser.updated_at) {
          return prev;
        }
        return currentUser;
      });
      if (currentUser) {
        fetchUserRole(currentUser.id, currentUser.user_metadata?.role, currentUser).finally(() => {
          if (mounted) setLoading(false);
        });
      } else {
        setLoading(false);
      }
    }).catch(() => {
      if (mounted) setLoading(false);
    });

    const { data: { subscription } } = supabase.auth.onAuthStateChange((_event, session) => {
      if (!mounted) return;
      setSession(session);
      const currentUser = session?.user ?? null;
      if (!currentUser && typeof window !== 'undefined' && localStorage.getItem('profilehub_demo_mode') === 'true') {
        applyDemoFallback();
        return;
      }
      setUser(prev => {
        if (!currentUser) return null;
        if (prev && prev.id === currentUser.id && prev.email === currentUser.email && prev.updated_at === currentUser.updated_at) {
          return prev;
        }
        return currentUser;
      });
      if (currentUser) {
        // Tránh gọi supabase.from() đồng bộ bên trong onAuthStateChange để không bị deadlock navigator.locks giữa các tab
        setTimeout(() => {
          if (!mounted) return;
          fetchUserRole(currentUser.id, currentUser.user_metadata?.role, currentUser).finally(() => {
            if (mounted) setLoading(false);
          });
        }, 0);
      } else {
        setLoading(false);
      }
    });

    return () => {
      mounted = false;
      subscription.unsubscribe();
    };
  }, [fetchUserRole]);

  // Lắng nghe thay đổi vai trò demo tức thì
  useEffect(() => {
    const handleStorageChange = () => {
      if (typeof window === 'undefined') return;
      const demoRole = localStorage.getItem('profilehub_demo_role') as UserRole;
      if (demoRole === 'recruiter' || demoRole === 'student') {
        setUserRole(prev => (prev === demoRole ? prev : demoRole));
        if (localStorage.getItem('profilehub_demo_mode') === 'true' && !session?.user) {
          const expectedId = demoRole === 'recruiter' ? 'demo_recruiter_alpaca' : 'demo_student_22114919';
          setUser(prev => (prev?.id === expectedId ? prev : createDemoUser(demoRole)));
        }
      }
    };
    window.addEventListener('storage', handleStorageChange);
    return () => window.removeEventListener('storage', handleStorageChange);
  }, [session]);

  const contextValue = useMemo(
    () => ({ session, user, userRole, loading, refreshUserRole }),
    [session, user, userRole, loading, refreshUserRole]
  );

  return (
    <AuthContext.Provider value={contextValue}>
      {loading ? (
        <div style={{ textAlign: 'center', marginTop: '20vh', fontFamily: 'Inter, sans-serif' }}>
          <h2>⏳ Đang kết nối hệ thống PROFILEHUB...</h2>
        </div>
      ) : (
        children
      )}
    </AuthContext.Provider>
  );
};

// eslint-disable-next-line react-refresh/only-export-components
export const useAuth = () => useContext(AuthContext);
