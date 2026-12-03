import { useState, useEffect } from 'react';

export type DeviceBreakpoint = 'mobile' | 'tablet' | 'desktop';

export interface ResponsiveState {
  width: number;
  isMobile: boolean;
  isTablet: boolean;
  isDesktop: boolean;
  device: DeviceBreakpoint;
}

/**
 * Tính toán trạng thái responsive chuẩn theo chiều rộng viewport:
 * - mobile: < 640px
 * - tablet: 640px - 1023px
 * - desktop: >= 1024px
 */
export function getResponsiveState(width: number): ResponsiveState {
  const safeWidth = Number.isFinite(width) && width > 0 ? width : 1280;
  const isMobile = safeWidth < 640;
  const isTablet = safeWidth >= 640 && safeWidth < 1024;
  const isDesktop = safeWidth >= 1024;
  const device: DeviceBreakpoint = isMobile ? 'mobile' : isTablet ? 'tablet' : 'desktop';

  return {
    width: safeWidth,
    isMobile,
    isTablet,
    isDesktop,
    device,
  };
}

/**
 * Hook theo dõi kích thước màn hình để điều chỉnh giao diện responsive trên mọi thiết bị.
 */
export function useResponsive(): ResponsiveState {
  const [state, setState] = useState<ResponsiveState>(() =>
    getResponsiveState(typeof window !== 'undefined' ? window.innerWidth : 1280)
  );

  useEffect(() => {
    if (typeof window === 'undefined') return;

    const handleResize = () => {
      const next = getResponsiveState(window.innerWidth);
      setState(prev => (prev.width === next.width && prev.device === next.device ? prev : next));
    };

    handleResize();
    window.addEventListener('resize', handleResize);
    return () => window.removeEventListener('resize', handleResize);
  }, []);

  return state;
}
