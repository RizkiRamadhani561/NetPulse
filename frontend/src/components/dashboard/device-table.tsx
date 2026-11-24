import React from 'react';
import { Badge } from '../ui/badge';

interface Device {
  id: string;
  name: string;
  ip: string;
  status: 'online' | 'offline' | 'warning';
  lastSeen: string;
  responseTime?: string;
}

interface DeviceTableProps {
  devices: Device[];
}

export function DeviceTable({ devices }: DeviceTableProps) {
  return (
    <div style={{ 
      background: 'var(--np-bg-card)',
      border: '1px solid var(--np-border)',
      borderRadius: 'var(--np-radius)',
      overflow: 'hidden'
    }}>
      <table className="np-table">
        <thead>
          <tr>
            <th>Device Name</th>
            <th>IP Address</th>
            <th>Status</th>
            <th>Last Seen</th>
            <th>Response Time</th>
          </tr>
        </thead>
        <tbody>
          {devices.map((device) => (
            <tr key={device.id}>
              <td style={{ fontWeight: 500 }}>{device.name}</td>
              <td style={{ color: 'var(--np-text-secondary)', fontFamily: 'monospace' }}>
                {device.ip}
              </td>
              <td>
                <Badge variant={device.status === 'online' ? 'success' : device.status === 'warning' ? 'warning' : 'danger'}>
                  {device.status.charAt(0).toUpperCase() + device.status.slice(1)}
                </Badge>
              </td>
              <td style={{ color: 'var(--np-text-secondary)' }}>{device.lastSeen}</td>
              <td style={{ color: 'var(--np-text-secondary)' }}>
                {device.responseTime || '-'}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
