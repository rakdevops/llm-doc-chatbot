import React from 'react';
import { Routes, Route } from 'react-router-dom';
import { useAuthStore } from '../store/authStore';
import EndUserChat from '../components/EndUserChat';
import AdminPanel from '../components/AdminPanel';
import RoleBasedAccess from '../components/RoleBasedAccess';

const Dashboard = () => {
  const { user } = useAuthStore();

  const TECHNICAL_ROLES = ['developer', 'tester', 'program_manager', 'admin'];
  const isTechnicalUser = TECHNICAL_ROLES.includes(user?.role);

  return (
    <div className="min-h-screen bg-gray-100">
      <div className="max-w-7xl mx-auto px-4 py-8">
        <Routes>
          <Route path="/" element={<EndUserChat />} />
          <Route path="/chat" element={<EndUserChat />} />
          {isTechnicalUser && (
            <Route path="/admin/*" element={<AdminPanel />} />
          )}
        </Routes>
      </div>
    </div>
  );
};

export default Dashboard;
