import React from 'react';

interface BadgeProps {
  children: React.ReactNode;
  variant?: 'success' | 'warning' | 'danger' | 'info';
  className?: string;
}

export function Badge({ children, variant = 'success', className = '' }: BadgeProps) {
  return (
    <span className={`np-badge np-badge--${variant} ${className}`}>
      {children}
    </span>
  );
}
