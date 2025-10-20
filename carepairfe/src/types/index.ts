
export interface CreateRepairOrderDTO {
  vehicle_id: string;
  estimated_hours: number;
  description?: string;
}

export interface RepairOrder {
  id: number;
  vehicle_id: string;
  estimated_hours: number;
  description?: string;
  status: 'pending' | 'in_progress' | 'completed';
}

export interface User {
  id: number;
  first_name: string;
  last_name: string;
  email: string;
}

export interface AuthContextType {
  user: User | null;
  login: (email: string, password: string) => Promise<void>;
  register: (user: User) => Promise<void>;
  logout: () => void;
}