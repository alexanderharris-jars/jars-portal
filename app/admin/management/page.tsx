"use client";

import React, { useState, useEffect } from 'react';
import { useSession } from 'next-auth/react';

// Icons
const IconPlus = () => <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" strokeWidth={2} stroke="currentColor" className="w-4 h-4"><path strokeLinecap="round" strokeLinejoin="round" d="M12 4.5v15m7.5-7.5h-15" /></svg>;
const IconLocation = () => <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" strokeWidth={1.5} stroke="currentColor" className="w-5 h-5"><path strokeLinecap="round" strokeLinejoin="round" d="M15 10.5a3 3 0 11-6 0 3 3 0 016 0z" /><path strokeLinecap="round" strokeLinejoin="round" d="M19.5 10.5c0 7.142-7.5 11.25-7.5 11.25S4.5 17.642 4.5 10.5a7.5 7.5 0 1115 0z" /></svg>;
const IconDepartment = () => <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" strokeWidth={1.5} stroke="currentColor" className="w-5 h-5"><path strokeLinecap="round" strokeLinejoin="round" d="M18 18.72a9.094 9.094 0 003.741-.479 3 3 0 00-4.682-2.72m.94 3.198l.001.031c0 .225-.012.447-.037.666A11.944 11.944 0 0112 21c-2.17 0-4.207-.576-5.963-1.584A6.062 6.062 0 016 18.719m12 0a5.971 5.971 0 00-.941-3.197m0 0A5.995 5.995 0 0012 12.75a5.995 5.995 0 00-5.058 2.772m0 0a5.97 5.97 0 00-.94 3.197M15 6.75a3 3 0 11-6 0 3 3 0 016 0zm6 3a2.25 2.25 0 11-4.5 0 2.25 2.25 0 014.5 0zm-13.5 0a2.25 2.25 0 11-4.5 0 2.25 2.25 0 014.5 0z" /></svg>;
const IconBriefcase = () => <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" strokeWidth={1.5} stroke="currentColor" className="w-5 h-5"><path strokeLinecap="round" strokeLinejoin="round" d="M20.25 14.15v4.25c0 .621-.504 1.125-1.125 1.125H4.875c-.621 0-1.125-.504-1.125-1.125v-4.25m16.5 0a2.25 2.25 0 00-2.25-2.25H13.5m-9 0V9.45c0-.621.504-1.125 1.125-1.125h9.75c.621 0 1.125.504 1.125 1.125V14.15m-16.5 0a2.25 2.25 0 002.25 2.25H13.5m-9 0H3.375C2.754 16.4 2.25 15.896 2.25 15.275V9.45L3.375 9.45M12 18.75h.008v.008H12V18.75z" /></svg>;

export default function ManagementPage() {
  const { data: session } = useSession();
  const [locations, setLocations] = useState([]);
  const [departments, setDepartments] = useState([]);
  const [roles, setRoles] = useState([]);
  const [filters, setFilters] = useState({ locations: '', departments: '', roles: '' });
  const [editing, setEditing] = useState({ type: null as string | null, id: null as number | null, name: '', department_id: '' as string | number | null });
  
  const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:5000';

  useEffect(() => { if (session) loadData(); }, [session]);

  const loadData = async () => {
    try {
      const headers = { Authorization: `Bearer ${(session as any).accessToken}` };
      const [lRes, dRes, rRes] = await Promise.all([
        fetch(`${apiUrl}/api/locations`, { headers }), 
        fetch(`${apiUrl}/api/departments`, { headers }),
        fetch(`${apiUrl}/api/roles`, { headers })
      ]);
      setLocations(await lRes.json());
      setDepartments(await dRes.json());
      setRoles(await rRes.json());
    } catch (err) {
      console.error("Failed to load management data", err);
    }
  };

  const handleSave = async (type: string) => {
    if (!editing.name || !session) return;
    const isUpdate = editing.id !== null;
    const url = isUpdate ? `${apiUrl}/api/${type}/${editing.id}` : `${apiUrl}/api/${type}`;
    
    const body: any = { name: editing.name };
    if (type === 'roles') {
      body.role_name = editing.name;
      body.department_id = editing.department_id || null;
    }

    await fetch(url, {
      method: isUpdate ? 'PUT' : 'POST',
      headers: { 
        'Content-Type': 'application/json', 
        Authorization: `Bearer ${(session as any).accessToken}` 
      },
      body: JSON.stringify(body)
    });
    setEditing({ type: null, id: null, name: '', department_id: '' });
    loadData();
  };

  const handleDelete = async (type: string, id: number, name: string) => {
    if (!session || !confirm(`Are you sure you want to delete "${name}"?`)) return;
    await fetch(`${apiUrl}/api/${type}/${id}`, {
      method: 'DELETE',
      headers: { Authorization: `Bearer ${(session as any).accessToken}` }
    });
    loadData();
  };

  const getFilteredData = (data: any[], type: string, nameKey: string) => {
    const query = filters[type as keyof typeof filters].toLowerCase();
    return data.filter(item => item[nameKey].toLowerCase().includes(query));
  };

  const renderSection = (title: string, type: string, data: any[], icon: React.ReactNode, nameKey: string = 'name') => {
    const filtered = getFilteredData(data, type, nameKey);
    
    return (
      <div className="bg-white dark:bg-gray-950 shadow-sm border border-gray-200 dark:border-gray-800 rounded-2xl overflow-hidden flex flex-col h-[700px] transition-all hover:shadow-md">
        <div className="p-5 border-b border-gray-100 dark:border-gray-800 bg-gray-50/50 dark:bg-gray-900/50">
          <div className="flex items-center gap-3 mb-4">
            <div className="p-2 rounded-lg bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 text-gray-500">
              {icon}
            </div>
            <h2 className="text-lg font-black tracking-tight text-gray-900 dark:text-white">{title}</h2>
          </div>
          
          <div className="space-y-3">
            <div className="flex flex-col gap-2">
              <div className="flex gap-2">
                <input 
                  className="flex-1 rounded-xl border border-gray-200 bg-white px-3 py-2 text-sm placeholder-gray-400 focus:border-black focus:ring-1 focus:ring-black dark:border-gray-800 dark:bg-gray-900 dark:text-white dark:focus:border-white"
                  placeholder={`New ${title.slice(0, -1)}...`} 
                  value={editing.type === type && !editing.id ? editing.name : ''}
                  onChange={(e) => setEditing({ ...editing, type, id: null, name: e.target.value })}
                  onKeyDown={(e) => e.key === 'Enter' && editing.type === type && !editing.id && handleSave(type)}
                />
                <button 
                  onClick={() => handleSave(type)} 
                  disabled={editing.type !== type || editing.id !== null || !editing.name}
                  className="p-2 bg-black text-white dark:bg-white dark:text-black rounded-xl disabled:opacity-30 transition-all hover:scale-105 active:scale-95 shadow-sm"
                >
                  <IconPlus />
                </button>
              </div>
              {type === 'roles' && editing.type === type && !editing.id && (
                <select 
                  className="w-full rounded-xl border border-gray-200 bg-white px-3 py-2 text-sm focus:border-black focus:ring-1 focus:ring-black dark:border-gray-800 dark:bg-gray-900 dark:text-white"
                  value={editing.department_id || ''}
                  onChange={(e) => setEditing({ ...editing, department_id: e.target.value })}
                >
                  <option value="">No Department Assigned</option>
                  {departments.map((d: any) => <option key={d.id} value={d.id}>{d.name}</option>)}
                </select>
              )}
            </div>
            
            <div className="relative">
              <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none text-gray-400">
                <svg className="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" /></svg>
              </div>
              <input 
                className="w-full pl-9 pr-3 py-1.5 rounded-lg border border-transparent bg-gray-100 dark:bg-gray-800 text-[11px] font-medium focus:bg-white dark:focus:bg-gray-900 transition-all"
                placeholder={`Filter ${title.toLowerCase()}...`} 
                value={filters[type as keyof typeof filters]}
                onChange={(e) => setFilters({ ...filters, [type]: e.target.value })}
              />
            </div>
          </div>
        </div>

        <ul className="flex-1 overflow-y-auto divide-y divide-gray-100 dark:divide-gray-800">
          {filtered.length === 0 ? (
            <li className="p-12 text-center">
              <p className="text-xs font-bold text-gray-400 uppercase tracking-widest">No Results Found</p>
            </li>
          ) : (
            filtered.map((item: any) => (
              <li key={item.id} className="p-4 flex justify-between items-center hover:bg-gray-50 dark:hover:bg-gray-900/40 transition-colors group">
                {editing.type === type && editing.id === item.id ? (
                  <div className="flex flex-col gap-2 w-full mr-4">
                    <input 
                      className="block w-full rounded-lg border border-black bg-white px-2 py-1 text-sm shadow-sm dark:bg-gray-900 dark:text-white"
                      value={editing.name} 
                      onChange={(e) => setEditing({ ...editing, name: e.target.value })} 
                      onKeyDown={(e) => e.key === 'Enter' && handleSave(type)}
                      autoFocus 
                    />
                    {type === 'roles' && (
                      <select
                        className="block w-full rounded-lg border border-black bg-white px-2 py-1 text-sm shadow-sm dark:bg-gray-900 dark:text-white"
                        value={editing.department_id || ''}
                        onChange={(e) => setEditing({ ...editing, department_id: e.target.value })}
                      >
                        <option value="">No Department</option>
                        {departments.map((d: any) => <option key={d.id} value={d.id}>{d.name}</option>)}
                      </select>
                    )}
                  </div>
                ) : (
                  <div className="flex flex-col pr-4 overflow-hidden">
                    <span className="text-sm font-bold text-gray-700 dark:text-gray-300 truncate">
                      {item[nameKey]}
                    </span>
                    {type === 'roles' && item.department_id && (
                      <span className="text-[10px] text-gray-400 uppercase tracking-wider truncate">
                        {departments.find((d: any) => d.id === item.department_id)?.name || 'Unknown Dept'}
                      </span>
                    )}
                  </div>
                )}
                <div className="flex gap-3 opacity-0 group-hover:opacity-100 focus-within:opacity-100 transition-opacity">
                  <button 
                    onClick={() => editing.type === type && editing.id === item.id ? handleSave(type) : setEditing({ type, id: item.id, name: item[nameKey], department_id: item.department_id || '' })} 
                    className="text-[11px] font-black uppercase tracking-widest text-blue-600 hover:text-blue-500 dark:text-blue-400"
                  >
                    {editing.type === type && editing.id === item.id ? 'Save' : 'Edit'}
                  </button>
                  <button 
                    onClick={() => handleDelete(type, item.id, item[nameKey])} 
                    className="text-[11px] font-black uppercase tracking-widest text-red-600 hover:text-red-500"
                  >
                    Delete
                  </button>
                </div>
              </li>
            ))
          )}
        </ul>
      </div>
    );
  };

  if (!session) return <div className="text-red-500 font-semibold text-center mt-10 uppercase tracking-widest">Access Denied. Please sign in.</div>;

  return (
    <div className="max-w-7xl mx-auto space-y-10 animate-in fade-in duration-500">
      <div>
        <h2 className="text-3xl font-black tracking-tighter text-gray-900 dark:text-white">Data Management</h2>
        <p className="mt-1 text-gray-500 dark:text-gray-400 font-medium">
          Standardize foundational data used across onboarding, registry, and workflows.
        </p>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
        {renderSection('Locations', 'locations', locations, <IconLocation />)}
        {renderSection('Departments', 'departments', departments, <IconDepartment />)}
        {renderSection('Job Titles', 'roles', roles, <IconBriefcase />, 'role_name')}
      </div>
    </div>
  );
}
