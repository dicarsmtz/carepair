import React, { useState } from 'react';
import { createRepairOrder } from '../../services/api';
import { useNavigate } from 'react-router';

const RepairOrderForm = () => {
  const navigate = useNavigate();
  const [vehicleId, setVehicleId] = useState('');
  const [estimatedHours, setEstimatedHours] = useState('');
  const [description, setDescription] = useState('');

  const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    createRepairOrder({
      vehicle_id: vehicleId,
      estimated_hours: Number(estimatedHours),
      description,
    });
    navigate('/repair-orders', { replace: true });
  };

  return (
    <form onSubmit={handleSubmit}>
      <div>
        <label htmlFor="vehicleId">Vehicle ID:</label>
        <input
          type="text"
          id="vehicleId"
          value={vehicleId}
          onChange={(e) => setVehicleId(e.target.value)}
          required
        />
      </div>
      <div>
        <label htmlFor="estimatedHours">Estimated Hours:</label>
        <input
          type="number"
          id="estimatedHours"
          value={estimatedHours}
          min="0"
          onChange={(e) => setEstimatedHours(e.target.value)}
          required
        />
      </div>
      <div>
        <label htmlFor="description">Description (optional):</label>
        <textarea
          id="description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />
      </div>
      <button type="submit">Create Repair Order</button>
    </form>
  );
};

export default RepairOrderForm;