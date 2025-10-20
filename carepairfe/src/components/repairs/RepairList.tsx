import type { RepairOrder } from '../../types';
import RepairCard from './RepairCard';

interface RepairListProps {
  repairOrders: Array<RepairOrder>;
}

const RepairList = ({ repairOrders }: RepairListProps) => {
  return (
    <div>
      {repairOrders?.length === 0 ? (
        <p>No repair orders found.</p>
      ) : (
        repairOrders?.map((order) => (
          <RepairCard key={order.id} order={order} />
        ))
      )}
    </div>
  );
};

export default RepairList;