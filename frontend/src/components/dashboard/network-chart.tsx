import React from 'react';

interface ChartProps {
  title: string;
  data?: number[];
  height?: number;
}

export function NetworkChart({ title, data = [], height = 200 }: ChartProps) {
  // Simple SVG line chart
  const max = Math.max(...data, 100);
  const points = data.map((value, i) => {
    const x = (i / (data.length - 1)) * 100;
    const y = 100 - (value / max) * 80;
    return `${x},${y}`;
  }).join(' ');

  return (
    <div style={{
      background: 'var(--np-bg-card)',
      border: '1px solid var(--np-border)',
      borderRadius: 'var(--np-radius)',
      padding: '1.5rem',
    }}>
      <h3 style={{ 
        fontSize: '1rem', 
        fontWeight: 600, 
        marginBottom: '1rem',
        color: 'var(--np-text-primary)'
      }}>
        {title}
      </h3>
      
      <div style={{ position: 'relative', height: `${height}px` }}>
        <svg 
          viewBox="0 0 100 100" 
          style={{ width: '100%', height: '100%' }}
          preserveAspectRatio="none"
        >
          <defs>
            <linearGradient id="chartGradient" x1="0%" y1="0%" x2="0%" y2="100%">
              <stop offset="0%" stopColor="var(--np-primary)" stopOpacity="0.3" />
              <stop offset="100%" stopColor="var(--np-primary)" stopOpacity="0.05" />
            </linearGradient>
          </defs>
          
          {/* Fill area */}
          <polygon 
            points={`0,100 ${points} 100,100`}
            fill="url(#chartGradient)"
          />
          
          {/* Line */}
          <polyline
            points={points}
            fill="none"
            stroke="var(--np-primary)"
            strokeWidth="0.5"
            vectorEffect="non-scaling-stroke"
          />
        </svg>
      </div>
    </div>
  );
}
