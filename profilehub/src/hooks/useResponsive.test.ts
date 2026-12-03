import { describe, it, expect } from 'vitest';
import { getResponsiveState } from './useResponsive';

describe('getResponsiveState', () => {
  it('nhận diện đúng thiết bị mobile (< 640px)', () => {
    const state = getResponsiveState(375);
    expect(state.isMobile).toBe(true);
    expect(state.isTablet).toBe(false);
    expect(state.isDesktop).toBe(false);
    expect(state.device).toBe('mobile');
  });

  it('nhận diện đúng thiết bị tablet (640px - 1023px)', () => {
    const state = getResponsiveState(768);
    expect(state.isMobile).toBe(false);
    expect(state.isTablet).toBe(true);
    expect(state.isDesktop).toBe(false);
    expect(state.device).toBe('tablet');
  });

  it('nhận diện đúng thiết bị desktop (>= 1024px)', () => {
    const state = getResponsiveState(1280);
    expect(state.isMobile).toBe(false);
    expect(state.isTablet).toBe(false);
    expect(state.isDesktop).toBe(true);
    expect(state.device).toBe('desktop');
  });
});
