import React from 'react';
import Link from 'next/link';
import { Icon } from '../ui/icons';

interface NavItemProps {
  href: string;
  icon: string;
  label: string;
  active?: boolean;
  count?: string;
}

function NavItem({ href, icon, label, active, count }: NavItemProps) {
  return (
    <Link 
      href={href as never}
      style={{
        display: 'flex',
        alignItems: 'center',
        gap: '12px',
        padding: '10px 12px',
        borderRadius: 'var(--np-radius-sm)',
        color: active ? 'var(--np-accent)' : 'var(--np-text-soft)',
        background: active ? 'rgba(99, 230, 210, 0.1)' : 'transparent',
        textDecoration: 'none',
        transition: 'all 0.15s',
        fontSize: '14px',
        fontWeight: 500,
      }}
      aria-current={active ? 'page' : undefined}
    >
      <Icon id={icon} size={20} />
      <span style={{ flex: 1 }}>{label}</span>
      {count && (
        <span style={{
          background: 'var(--np-surface-3)',
          color: 'var(--np-muted)',
          padding: '2px 8px',
          borderRadius: '999px',
          fontSize: '12px',
          fontWeight: 600,
        }}>
          {count}
        </span>
      )}
    </Link>
  );
}

interface SidebarProps {
  children?: React.ReactNode;
}

export function Sidebar({ children }: SidebarProps) {
  return (
    <aside style={{
      width: 'var(--np-sidebar-width)',
      background: 'var(--np-sidebar)',
      borderRight: '1px solid var(--np-border)',
      height: '100vh',
      position: 'fixed',
      left: 0,
      top: 0,
      padding: '20px 16px',
      display: 'flex',
      flexDirection: 'column',
      gap: '24px',
    }}>
      {/* Brand */}
      <div style={{
        display: 'flex',
        alignItems: 'center',
        gap: '12px',
        paddingLeft: '4px',
      }}>
        <div style={{
          width: '36px',
          height: '36px',
          borderRadius: 'var(--np-radius-sm)',
          background: 'var(--np-accent)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          color: 'var(--np-bg)',
          fontWeight: 700,
          fontSize: '18px',
        }}>
          N
        </div>
        <div>
          <span style={{ fontSize: '18px', fontWeight: 700 }}>
            Net<span style={{ color: 'var(--np-accent)' }}>Pulse</span>
          </span>
          <p style={{ fontSize: '11px', color: 'var(--np-muted)', marginTop: '2px' }}>
            Network operations
          </p>
        </div>
      </div>

      {/* Workspace selector */}
      <div style={{
        display: 'flex',
        alignItems: 'center',
        gap: '12px',
        padding: '12px',
        background: 'var(--np-surface)',
        border: '1px solid var(--np-border)',
        borderRadius: 'var(--np-radius-sm)',
      }}>
        <div style={{
          width: '32px',
          height: '32px',
          borderRadius: '6px',
          background: 'var(--np-surface-2)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          fontSize: '12px',
          fontWeight: 600,
          color: 'var(--np-accent)',
        }}>
          NP
        </div>
        <div style={{ flex: 1 }}>
          <p style={{ fontSize: '13px', fontWeight: 500 }}>Operations workspace</p>
          <p style={{ fontSize: '12px', color: 'var(--np-muted)' }}>Jakarta · Production</p>
        </div>
      </div>

      {/* Navigation */}
      <nav style={{ display: 'flex', flexDirection: 'column', gap: '4px', flex: 1 }}>
        {children}
      </nav>
    </aside>
  );
}

Sidebar.Item = NavItem;
