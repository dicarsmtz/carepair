import React from "react";
import type { RepairOrder } from "../types";
import { getRepairOrders } from "../services/api";

const useRepairOrders = () => {
  const [repairOrders, setRepairOrders] = React.useState<RepairOrder[]>([]);
  const [loading, setLoading] = React.useState<boolean>(false);

  const fetchRepairOrders = React.useCallback(async (filters = {}) => {
    setLoading(true);
    try {
      const data = await getRepairOrders(filters);
      setRepairOrders(data);
    } catch (err) {
      console.error(err);
    }
    setLoading(false);
  }, []);

  return {
    loading,
    repairOrders,
    fetchRepairOrders,
  };
};

export default useRepairOrders;