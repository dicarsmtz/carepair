import React, { useState, useEffect } from 'react';

interface FiltersState {
  status: string;
  vehicle_id: string;
}

interface FiltersProps {
  filters: FiltersState;
  setFilters: React.Dispatch<React.SetStateAction<FiltersState>>;
}

const Filters: React.FC<FiltersProps> = ({ filters, setFilters }) => {
  const [vehicleIdInput, setVehicleIdInput] = useState(filters.vehicle_id);

  useEffect(() => {
    const timeout = setTimeout(() => {
      setFilters(prev => ({ ...prev, vehicle_id: vehicleIdInput }));
    }, 300);

    return () => clearTimeout(timeout);
  }, [vehicleIdInput, setFilters]);

  const handleStatusChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    setFilters({ ...filters, status: e.target.value });
  };

  const handleVehicleIdChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setVehicleIdInput(e.target.value); // update local state
  };

  return (
    <div className="filters">
      <select value={filters.status} onChange={handleStatusChange}>
        <option value="">All Statuses</option>
        <option value="pending">Pending</option>
        <option value="in_progress">In Progress</option>
        <option value="completed">Completed</option>
      </select>
      <input
        type="text"
        placeholder="Vehicle ID"
        value={vehicleIdInput}
        onChange={handleVehicleIdChange}
      />
    </div>
  );
};

export default Filters;
