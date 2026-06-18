import React from 'react';
import { useAuthStore } from '../store/authStore';

const RoleBasedAccess = ({ requiredRoles, children }) => {
  const { user } = useAuthStore();

  if (!user || !requiredRoles.includes(user.role)) {
    return null;
  }

  return children;
};

export default RoleBasedAccess;
