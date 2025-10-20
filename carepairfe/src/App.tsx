import { BrowserRouter, Routes, Route, Navigate } from 'react-router';
import Login from './pages/Login';
import Register from './pages/Register';
import CreateRepairOrder from './pages/CreateRepairOrder';
import ListCarRepairs from './pages/ListCarRepairs';
import Header from './components/common/Header';
import ProtectedRoute from './components/common/ProtectedRoute';
import { useAuth } from './context/AuthContext';

const App = () => {
  const { isAuthenticated } = useAuth();

  return (
    <BrowserRouter>
      <Header />
      <Routes>
        <Route index element={<Navigate to="/repair-orders" replace />} />
        {!isAuthenticated && <Route path="/login" element={<Login />} />}
        {!isAuthenticated && <Route path="/register" element={<Register />} />}

        <Route path="/repair-orders" element={<ProtectedRoute />}>
          <Route index element={<ListCarRepairs />} />
          <Route path="create" element={<CreateRepairOrder />} />
        </Route>

        <Route path="*" element={<h1>404 - Page Not Found</h1>} />
      </Routes>
    </BrowserRouter>
  );
};

export default App;
