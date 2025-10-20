import React from 'react';
import type { RepairOrder } from '../../types';

interface RepairCardProps {
  order: RepairOrder;
}

const RepairCard: React.FC<RepairCardProps> = ({ order }) => {
  return (
    <div className="repair-card">
      <h3>Vehicle ID: {order.vehicle_id}</h3>
      <p>Estimated Hours: {order.estimated_hours}</p>
      {order.description && <p>Description: {order.description}</p>}
      <p>Status: {order.status}</p>
    </div>
  );
};

export default RepairCard;