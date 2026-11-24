import React from 'react';

interface StatCardProps {
  label: string;
  value: string | number;
  icon?: React.ReactNode;
  trend?: {
    value: string;
    positive: boolean;
  };
  className?: string;
}

export function StatCard({ label, value, icon, trend, className = '' }: StatCardProps) {
  return (
    <div className={`np-stat-card ${className}`}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
        <div style={{ flex: 1 }}>
          <div className="np-stat-label">{label}</div>
          <div className="np-stat-value">{value}</div>
          {trend && (
            <div style={{ 
              color: trend.positive ? 'var(--np-success)' : 'var(--np-danger)',
              fontSize: '0.875rem',
              marginTop: '0.5rem'
            }}>
              {trend.positive ? '↑' : '↓'} {trend.value}
            </div>
          )}
        </div>
        {icon && (
          <div style={{ 
            color: 'var(--np-primary)',
            opacity: 0.6,
            fontSize: '1.5rem'
          }}>
            {icon}
          </div>
        )}
      </div>
    </div>
  );
}
