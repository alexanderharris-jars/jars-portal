"use client";

import { useState, useEffect } from "react";
import { useSession } from "next-auth/react";

// Icons
const IconSearch = () => <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" strokeWidth={1.5} stroke="currentColor" className="w-4 h-4"><path strokeLinecap="round" strokeLinejoin="round" d="M21 21l-5.197-5.197m0 0A7.5 7.5 0 105.196 5.196a7.5 7.5 0 0010.607 10.607z" /></svg>;
const IconShield = () => <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" strokeWidth={1.5} stroke="currentColor" className="w-5 h-5"><path strokeLinecap="round" strokeLinejoin="round" d="M9 12.75L11.25 15 15 9.75m-3-7.036A11.959 11.959 0 013.598 6.226a.91.91 0 00-.807.88 12.035 12.035 0 0010.707 11.127 12.035 12.035 0 0010.707-11.127.91.91 0 00-.807-.88 11.959 11.959 0 01-8.402-3.512z" /></svg>;
const IconCpu = () => <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" strokeWidth={1.5} stroke="currentColor" className="w-5 h-5"><path strokeLinecap="round" strokeLinejoin="round" d="M8.25 3v1.5M4.5 8.25H3m18 0h-1.5M4.5 12H3m18 0h-1.5m-15 3.75H3m18 0h-1.5M8.25 19.5V21M12 3v1.5m0 15V21m3.75-18v1.5m0 15V21m-9-1.5h10.5a2.25 2.25 0 002.25-2.25V6.75a2.25 2.25 0 00-2.25-2.25H6.75A2.25 2.25 0 004.5 6.75v10.5a2.25 2.25 0 002.25 2.25zm.75-12h9v9h-9v-9z" /></svg>;

export default function RegistryPage() {
  const { data: session } = useSession();
  const [platforms, setPlatforms] = useState<any[]>([]);
  const [roles, setRoles] = useState<any[]>([]);
  const [selectedRole, setSelectedRole] = useState<any>(null);
  const [mappings, setMappings] = useState<any[]>([]);
  const [newPlatformName, setNewPlatformName] = useState("");
  const [newPlatformDept, setNewPlatformDept] = useState("");
  const [newPlatformDesc, setNewPlatformDesc] = useState("");
  const [editingPlatform, setEditingPlatform] = useState<number | null>(null);
  const [departments, setDepartments] = useState<any[]>([]);
  const [roleSearch, setRoleSearch] = useState("");
  const [viewMode, setViewMode] = useState<'role' | 'platform'>('role');
  const [selectedPlatformView, setSelectedPlatformView] = useState<any>(null);
  const [platformRoles, setPlatformRoles] = useState<number[]>([]);

  const apiFetch = (url: string, options: any = {}) => {
    return fetch(`${process.env.NEXT_PUBLIC_API_URL}${url}`, {
      ...options, 
      headers: {
        ...options.headers,
        Authorization: `Bearer ${(session as any)?.accessToken}`,
        "Content-Type": "application/json",
      },
    }).then(res => res.json());
  };

  const loadPlatforms = () => apiFetch("/api/platforms").then(res => Array.isArray(res) ? setPlatforms(res) : []);
  const loadRoles = () => apiFetch("/api/roles").then(res => Array.isArray(res) ? setRoles(res) : []);

  useEffect(() => {
    if (session) {
      loadPlatforms();
      loadRoles();
      apiFetch("/api/departments").then(res => Array.isArray(res) ? setDepartments(res) : []);
    }
  }, [session]);

  useEffect(() => {
    if (selectedRole) {
      apiFetch(`/api/role-mappings/${selectedRole.id}`).then(res => Array.isArray(res) ? setMappings(res) : setMappings([]));
    }
  }, [selectedRole]);

  useEffect(() => {
    if (selectedPlatformView) {
      apiFetch(`/api/platform-mappings/${selectedPlatformView.id}`).then(res => Array.isArray(res) ? setPlatformRoles(res.map((r: any) => r.role_id)) : setPlatformRoles([]));
    }
  }, [selectedPlatformView]);

  const togglePlatformRole = async (roleId: number) => {
    if (!selectedPlatformView) return;
    const isAssigned = platformRoles.includes(roleId);
    const newRoles = isAssigned ? platformRoles.filter(id => id !== roleId) : [...platformRoles, roleId];
    setPlatformRoles(newRoles);
    await apiFetch(`/api/platform-mappings/${selectedPlatformView.id}`, {
      method: 'POST',
      body: JSON.stringify({ role_ids: newRoles })
    });
  };

  const addPlatform = async () => {
    if (!newPlatformName) return;
    await apiFetch("/api/platforms", {
      method: "POST",
      body: JSON.stringify({
        name: newPlatformName,
        description: newPlatformDesc || null,
        department_id: newPlatformDept || null
      }),
    });
    setNewPlatformName("");
    setNewPlatformDesc("");
    setNewPlatformDept("");
    loadPlatforms();
  };

  const deletePlatform = async (id: number) => {
    if (!confirm("WARNING: Deleting this platform will permanently remove it from all role mappings. Proceed?")) return;
    await apiFetch(`/api/platforms/${id}`, { method: "DELETE" });
    loadPlatforms();
  };

  const updatePlatformDept = async (platformId: number, deptId: string) => {
    const platform = platforms.find(p => p.id === platformId);
    await apiFetch(`/api/platforms/${platformId}`, {
      method: "PUT",
      body: JSON.stringify({ name: platform.name, description: platform.description || null, department_id: deptId || null }),
    });
    setEditingPlatform(null);
    loadPlatforms();
  };

  const addMapping = async (platformId: number) => {
    if (!selectedRole) return;
    await apiFetch(`/api/role-mappings/${selectedRole.id}`, {
      method: "POST",
      body: JSON.stringify({ platform_id: platformId, provisioning_action: "automatic" }),
    });
    apiFetch(`/api/role-mappings/${selectedRole.id}`).then(setMappings);
  };

  const removeMapping = async (platformId: number) => {
    if (!selectedRole) return;
    await apiFetch(`/api/role-mappings/${selectedRole.id}/${platformId}`, { method: "DELETE" });
    apiFetch(`/api/role-mappings/${selectedRole.id}`).then(setMappings);
  };

  const filteredRoles = roles.filter(r => 
    r.role_name.toLowerCase().includes(roleSearch.toLowerCase()) || 
    r.department?.toLowerCase().includes(roleSearch.toLowerCase())
  );

  if (!session) return <div className="p-10 text-center font-bold">Access Denied</div>;

  return (
    <div className="max-w-7xl mx-auto space-y-8 animate-in fade-in duration-500">
      <header>
        <h2 className="text-3xl font-black tracking-tighter text-gray-900 dark:text-white">Software Access Matrix</h2>
        <p className="text-gray-500 dark:text-gray-400">Map required software platforms to company roles to automate IT provisioning.</p>
      </header>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        <div className="lg:col-span-4 flex flex-col gap-4">
          <div className="flex bg-gray-100 dark:bg-gray-800 p-1 rounded-xl">
            <button 
              onClick={() => { setViewMode('role'); setSelectedPlatformView(null); }}
              className={`flex-1 py-2 text-xs font-bold uppercase tracking-wider rounded-lg transition-all ${viewMode === 'role' ? 'bg-white dark:bg-gray-700 shadow text-black dark:text-white' : 'text-gray-500 hover:text-gray-700 dark:hover:text-gray-300'}`}
            >
              Role View
            </button>
            <button 
              onClick={() => { setViewMode('platform'); setSelectedRole(null); }}
              className={`flex-1 py-2 text-xs font-bold uppercase tracking-wider rounded-lg transition-all ${viewMode === 'platform' ? 'bg-white dark:bg-gray-700 shadow text-black dark:text-white' : 'text-gray-500 hover:text-gray-700 dark:hover:text-gray-300'}`}
            >
              Platform View
            </button>
          </div>
          <div className="relative">
            <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none text-gray-400">
              <IconSearch />
            </div>
            <input 
              type="text" 
              placeholder="Search roles or departments..."
              value={roleSearch}
              onChange={(e) => setRoleSearch(e.target.value)}
              className="block w-full pl-10 pr-3 py-2 border border-gray-200 dark:border-gray-800 rounded-xl bg-white dark:bg-gray-900 text-sm focus:ring-black focus:border-black dark:focus:ring-white dark:focus:border-white"
            />
          </div>

          <div className="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-2xl overflow-hidden shadow-sm h-[600px] flex flex-col">
            <div className="p-4 border-b border-gray-100 dark:border-gray-800 bg-gray-50/50 dark:bg-gray-800/50 font-bold text-[10px] uppercase tracking-widest text-gray-400">
              {viewMode === 'role' ? `Job Titles / Roles (${filteredRoles.length})` : `Platforms (${platforms.length})`}
            </div>
            <div className="overflow-y-auto flex-1 p-2 space-y-1">
              {viewMode === 'role' ? (
                filteredRoles.map(r => (
                  <button 
                    key={r.id} 
                    onClick={() => setSelectedRole(r)}
                    className={`w-full text-left p-3 rounded-xl transition-all duration-200 ${ 
                      selectedRole?.id === r.id 
                        ? "bg-black text-white shadow-md transform scale-[1.02] dark:bg-white dark:text-black" 
                        : "hover:bg-gray-100 dark:hover:bg-gray-800 text-gray-700 dark:text-gray-300"
                    }`}
                  >
                    <div className="font-bold text-sm leading-tight">{r.role_name}</div>
                    <div className="text-[10px] opacity-60 uppercase tracking-wider mt-1">{r.department || 'General'} • {r.state || 'All States'}</div>
                  </button>
                ))
              ) : (
                platforms.map(p => (
                  <button 
                    key={p.id} 
                    onClick={() => setSelectedPlatformView(p)}
                    className={`w-full text-left p-3 rounded-xl transition-all duration-200 ${ 
                      selectedPlatformView?.id === p.id 
                        ? "bg-black text-white shadow-md transform scale-[1.02] dark:bg-white dark:text-black" 
                        : "hover:bg-gray-100 dark:hover:bg-gray-800 text-gray-700 dark:text-gray-300"
                    }`}
                  >
                    <div className="font-bold text-sm leading-tight">{p.name}</div>
                  </button>
                ))
              )}
            </div>
          </div>
        </div>

        <div className="lg:col-span-8 space-y-6">
          <div className="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-2xl p-8 shadow-sm min-h-[450px] relative">
            {viewMode === 'platform' && selectedPlatformView ? (
              <div className="animate-in slide-in-from-right-4 duration-300">
                <div className="flex justify-between items-start mb-10">
                  <div>
                    <div className="flex items-center gap-2 text-gray-400 mb-1">
                      <IconCpu />
                      <span className="text-[10px] font-bold uppercase tracking-widest">Bulk Assignment</span>
                    </div>
                    <h3 className="text-2xl font-black tracking-tight text-gray-900 dark:text-white">{selectedPlatformView.name}</h3>
                    <p className="text-sm text-gray-500 mt-1">Select roles that should automatically receive access to this platform.</p>
                  </div>
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3">
                  {roles.map(r => {
                    const isAssigned = platformRoles.includes(r.id);
                    return (
                      <button 
                        key={r.id}
                        onClick={() => togglePlatformRole(r.id)}
                        className={`flex flex-col items-start p-4 border rounded-xl transition-all text-left ${isAssigned ? 'border-black bg-black text-white dark:bg-white dark:border-white dark:text-black shadow-md' : 'border-gray-200 dark:border-gray-800 bg-gray-50/50 dark:bg-gray-900 hover:border-gray-400'}`}
                      >
                        <span className="text-sm font-bold">{r.role_name}</span>
                        <span className={`text-[10px] uppercase tracking-widest mt-1 ${isAssigned ? 'opacity-80' : 'text-gray-400'}`}>
                          {r.department || 'General'}
                        </span>
                      </button>
                    );
                  })}
                </div>
              </div>
            ) : viewMode === 'role' && selectedRole ? (
              <div className="animate-in slide-in-from-right-4 duration-300">
                <div className="flex justify-between items-start mb-10">
                  <div>
                    <div className="flex items-center gap-2 text-gray-400 mb-1">
                      <IconShield />
                      <span className="text-[10px] font-bold uppercase tracking-widest">Access Rights</span>
                    </div>
                    <div className="flex flex-col sm:flex-row sm:items-center gap-4">
                      <h3 className="text-2xl font-black tracking-tight text-gray-900 dark:text-white">{selectedRole.role_name}</h3>
                      <div className="h-8 px-3 flex items-center text-[10px] font-bold uppercase tracking-wider rounded-lg border border-gray-200 dark:border-gray-800 bg-gray-50 dark:bg-gray-800 text-gray-500">
                        {departments.find((d: any) => d.id === selectedRole.department_id)?.name || "Unassigned Department"}
                      </div>
                    </div>
                    <p className="text-sm text-gray-500 mt-1">Platforms below are automatically included in onboarding workflows.</p>
                  </div>
                </div>

                <div className="space-y-10">
                  <section>
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                      {mappings.length === 0 ? (
                        <div className="col-span-2 py-12 border-2 border-dashed border-gray-100 dark:border-gray-800 rounded-2xl text-center">
                          <p className="text-sm text-gray-400">No platforms assigned to this role yet.</p>
                        </div>
                      ) : (
                        mappings.map(m => (
                          <div key={m.platform_id} className="group flex items-center justify-between p-4 bg-gray-50 dark:bg-gray-800/40 border border-gray-100 dark:border-gray-800 rounded-xl hover:border-black dark:hover:border-white transition-all">
                            <div className="flex items-center gap-3">
                              <div className="w-8 h-8 rounded-lg bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-700 flex items-center justify-center text-gray-400 group-hover:text-black dark:group-hover:text-white">
                                <IconCpu />
                              </div>
                              <span className="font-bold text-gray-900 dark:text-white">{m.name}</span>
                            </div>
                            <button 
                              onClick={() => removeMapping(m.platform_id)} 
                              className="w-8 h-8 flex items-center justify-center rounded-full hover:bg-red-50 hover:text-red-600 text-gray-300 transition-colors"
                              title="Remove Platform"
                            >
                              ✕
                            </button>
                          </div>
                        ))
                      )}
                    </div>
                  </section>

                  <section className="pt-8 border-t border-gray-100 dark:border-gray-800">
                    <h4 className="text-xs font-black uppercase tracking-widest text-gray-400 mb-6">Available Platforms</h4>
                    <div className="flex flex-wrap gap-2">
                      {platforms.filter(p => !mappings.some(m => m.platform_id === p.id)).length === 0 ? (
                        <p className="text-xs text-gray-400 italic">All registered platforms are currently mapped.</p>
                      ) : (
                        platforms.filter(p => !mappings.some(m => m.platform_id === p.id)).map(p => (
                          <button 
                            key={p.id} 
                            onClick={() => addMapping(p.id)} 
                            className="px-4 py-2 bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 hover:border-black dark:hover:border-white hover:shadow-sm rounded-xl text-xs font-bold transition-all flex items-center gap-2 group"
                          >
                            <span className="text-gray-400 group-hover:text-black dark:group-hover:text-white">+</span>
                            {p.name}
                          </button>
                        ))
                      )}
                    </div>
                  </section>
                </div>
              </div>
            ) : (
              <div className="h-full flex flex-col items-center justify-center text-gray-400 space-y-4">
                <div className="w-16 h-16 rounded-full bg-gray-50 dark:bg-gray-800 flex items-center justify-center">
                  {viewMode === 'platform' ? <IconCpu /> : <IconShield />}
                </div>
                <p className="font-bold text-sm tracking-wide">Select a {viewMode === 'platform' ? 'platform' : 'role'} from the list to manage its access.</p>
              </div>
            )}
          </div>

          <div className="bg-gray-50 dark:bg-gray-950 border border-gray-200 dark:border-gray-800 rounded-2xl p-6">
            <div className="flex items-center justify-between mb-6">
              <h4 className="text-xs font-black uppercase tracking-widest text-gray-400">Global Platform Registry</h4>
            </div>
            <div className="flex flex-col sm:flex-row gap-2 mb-6">
              <input 
                value={newPlatformName} 
                onChange={(e) => setNewPlatformName(e.target.value)} 
                placeholder="Platform Name" 
                className="flex-1 h-11 px-4 rounded-xl border border-gray-200 dark:border-gray-800 bg-white dark:bg-gray-900 text-sm focus:ring-black dark:focus:ring-white"
              />
              <input 
                value={newPlatformDesc} 
                onChange={(e) => setNewPlatformDesc(e.target.value)} 
                placeholder="Description (Optional)" 
                className="flex-1 h-11 px-4 rounded-xl border border-gray-200 dark:border-gray-800 bg-white dark:bg-gray-900 text-sm focus:ring-black dark:focus:ring-white"
              />
              <select
                value={newPlatformDept}
                onChange={(e) => setNewPlatformDept(e.target.value)}
                className="h-11 px-4 rounded-xl border border-gray-200 dark:border-gray-800 bg-white dark:bg-gray-900 text-sm focus:ring-black dark:focus:ring-white"
              >
                <option value="">Owner Dept (Optional)</option>
                {departments.map(d => (
                  <option key={d.id} value={d.id}>{d.name}</option>
                ))}
              </select>
              <button 
                onClick={addPlatform}
                className="h-11 px-6 bg-black text-white dark:bg-white dark:text-black rounded-xl text-sm font-bold hover:opacity-90 active:scale-95 transition-all"
              >
                Register
              </button>
            </div>
            <div className="flex flex-wrap gap-2">
              {platforms.map(p => (
                <div key={p.id} className="group flex flex-col gap-1 p-2 bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl min-w-[140px]">
                  <div className="flex justify-between items-start">
                    <div className="flex flex-col">
                      <span className="text-xs font-bold text-gray-900 dark:text-gray-200">{p.name}</span>
                      {p.description && <span className="text-[10px] text-gray-500 line-clamp-2 mt-0.5" title={p.description}>{p.description}</span>}
                    </div>
                    <button 
                      onClick={() => deletePlatform(p.id)} 
                      className="text-gray-300 hover:text-red-500 transition-colors ml-2"
                    >
                      ✕
                    </button>
                  </div>
                  
                  {editingPlatform === p.id ? (
                    <select 
                      autoFocus
                      onBlur={() => setEditingPlatform(null)}
                      onChange={(e) => updatePlatformDept(p.id, e.target.value)}
                      className="text-[10px] bg-gray-50 dark:bg-gray-800 border-none rounded p-1 outline-none"
                      defaultValue={p.department_id || ""}
                    >
                      <option value="">Unassigned</option>
                      {departments.map(d => <option key={d.id} value={d.id}>{d.name}</option>)}
                    </select>
                  ) : (
                    <button 
                      onClick={() => setEditingPlatform(p.id)}
                      className="text-left text-[9px] text-gray-400 uppercase hover:text-black dark:hover:text-white transition-colors"
                    >
                      {p.department_name || "Click to Assign Dept"}
                    </button>
                  )}
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
