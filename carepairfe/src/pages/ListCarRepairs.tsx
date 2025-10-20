import React, { useState, useEffect } from 'react';
import RepairList from '../components/repairs/RepairList';
import Filters from '../components/repairs/Filters';
import useRepairOrders from '../hooks/useRepairOrders';
import { useNavigate } from 'react-router';

const ListCarRepairs: React.FC = () => {
  const navigate = useNavigate();
  const { repairOrders, loading, fetchRepairOrders } = useRepairOrders();
  const [filters, setFilters] = useState({ status: '', vehicle_id: '' });

  useEffect(() => {
      fetchRepairOrders(filters);
  }, [filters, fetchRepairOrders]);

  const handleAddRepairOrder = () => {
    navigate('/repair-orders/create', {replace: true});
  };

  return (
    <div>
      <h1>List of Car Repairs</h1>
      <Filters filters={filters} setFilters={setFilters} />
      <button onClick={handleAddRepairOrder}>Add New Repair Order</button>
      {loading ? <p>Loading...</p> : <RepairList repairOrders={repairOrders} />}
    </div>
  );
};

export default ListCarRepairs;