import React, { useState } from 'react';
import { Routes, Route, Link, useLocation } from 'react-router-dom';
import { Settings, FileText, Shield, Users } from 'lucide-react';
import TemplateManager from './admin/TemplateManager';
import ComplianceManager from './admin/ComplianceManager';

const AdminPanel = () => {
  const location = useLocation();

  const tabs = [
    { name: 'Templates', path: '/admin/templates', icon: FileText },
    { name: 'Compliance', path: '/admin/compliance', icon: Shield },
    { name: 'Settings', path: '/admin/settings', icon: Settings },
  ];

  return (
    <div className="bg-white rounded-lg shadow-lg overflow-hidden">
      <div className="flex border-b border-gray-200">
        {tabs.map((tab) => {
          const Icon = tab.icon;
          const isActive = location.pathname === tab.path;
          return (
            <Link
              key={tab.path}
              to={tab.path}
              className={`flex items-center gap-2 px-6 py-4 border-b-2 transition ${
                isActive
                  ? 'border-blue-600 text-blue-600'
                  : 'border-transparent text-gray-600 hover:text-gray-900'
              }`}
            >
              <Icon size={20} />
              {tab.name}
            </Link>
          );
        })}
      </div>

      <div className="p-6">
        <Routes>
          <Route path="/templates" element={<TemplateManager />} />
          <Route path="/compliance" element={<ComplianceManager />} />
          <Route path="/settings" element={<div>Settings page coming soon</div>} />
        </Routes>
      </div>
    </div>
  );
};

export default AdminPanel;
