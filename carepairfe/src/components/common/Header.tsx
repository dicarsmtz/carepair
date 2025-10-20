import React from 'react';
import { useAuth } from '../../context/AuthContext';
import { logoutUser } from '../../services/api';

const Header: React.FC = () => {
  const { isAuthenticated } = useAuth();
  return (
    <header>
      <h1>Vehicle Repair Estimates</h1>
      <nav>
        <ul>
          <li><a href="/">Home</a></li>
          {!isAuthenticated && (<li><a href="/login">Login</a></li>
          )}
          {!isAuthenticated && (<li><a href="/register">Register</a></li>
          )}
          <li><a href="/repair-orders/create">Create Repair Order</a></li>
          <li><a href="/repair-orders">List Car Repairs</a></li>
          {isAuthenticated && (<li><button onClick={logoutUser}>Logout</button></li>)}
        </ul>
      </nav>
    </header>
  );
};

export default Header;